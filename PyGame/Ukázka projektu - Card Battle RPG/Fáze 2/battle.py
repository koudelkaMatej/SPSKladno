"""Logika karetního souboje. Nepoužívá Pygame, takže jde snadno testovat."""
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Karta:
    """Jedna karta načtená z tabulky karty (mana = cena v mane)."""
    id: int
    nazev: str
    kategorie: str
    mana: int
    efekt_typ: str          # damage / block / heal / debuff
    hodnota: int
    cil: str                # jeden / vsichni / ja
    efekt: str | None       # stun / poison (jen u debuffů)
    odstrani_negativni: bool
    popis: str
    obrazek: str | None


def karta_z_radku(radek):
    """Převede řádek z databáze na Karta."""
    return Karta(
        id=radek["id"], nazev=radek["nazev"], kategorie=radek["kategorie"],
        mana=radek["mana"], efekt_typ=radek["efekt_typ"], hodnota=radek["hodnota"],
        cil=radek["cil"], efekt=radek["efekt"],
        odstrani_negativni=bool(radek["odstrani_negativni"]),
        popis=radek["popis"], obrazek=radek["obrazek"],
    )


def rozbalit_balicek(radky):
    """Řádky s počtem kusů převede na seznam karet (každý kus zvlášť)."""
    karty = []
    for radek in radky:
        karty.extend([karta_z_radku(radek)] * radek["pocet"])
    return karty


class Bojovnik:
    """Hráč nebo nepřítel: životy, mana, blok, balíček, ruka a negativní efekty."""

    def __init__(self, jmeno, max_hp, max_mana, velikost_ruky, balicek):
        self.jmeno = jmeno
        self.max_hp = max_hp
        self.hp = max_hp
        self.max_mana = max_mana
        self.mana = 0
        self.blok = 0
        self.velikost_ruky = velikost_ruky
        self.lizaci = list(balicek)
        random.shuffle(self.lizaci)
        self.ruka = []
        self.odhazovaci = []
        self.omraceni = 0       # kolik tahů ještě vynechá
        self.jed = []           # seznam [poškození, zbývající začátky tahu]

    def prijmout_poskozeni(self, hodnota):
        """Nejdřív ubere blok, zbytek životy. Vrátí skutečně ztracené životy."""
        pohlceno = min(self.blok, hodnota)
        self.blok -= pohlceno
        ztrata = hodnota - pohlceno
        self.hp = max(0, self.hp - ztrata)
        return ztrata

    def vylecit(self, hodnota):
        self.hp = min(self.max_hp, self.hp + hodnota)

    def ma_negativni_efekt(self):
        return bool(self.jed) or self.omraceni > 0

    def odstranit_negativni(self):
        """Odstraní jeden negativní efekt (nejdřív jed). Vrátí True, pokud něco odstranil."""
        if self.jed:
            self.jed.pop(0)
            return True
        if self.omraceni > 0:
            self.omraceni -= 1
            return True
        return False

    def lizat(self, pocet):
        """Líznutí karet; když dojde lízací balíček, zamíchá se odhazovací."""
        for _ in range(pocet):
            if not self.lizaci:
                self.lizaci, self.odhazovaci = self.odhazovaci, []
                random.shuffle(self.lizaci)
            if not self.lizaci:
                return
            self.ruka.append(self.lizaci.pop())

    def odhodit_ruku(self):
        self.odhazovaci.extend(self.ruka)
        self.ruka = []


class Souboj:
    """Tahový souboj hráče s nepřítelem. Hráč začíná."""

    def __init__(self, hrac, nepritel):
        self.hrac = hrac
        self.nepritel = nepritel
        self.na_tahu = hrac
        self.kolo = 1
        self.vitez = None       # "hrac" / "nepritel" / None
        self.log = []
        self._zacit_tah()

    def protivnik(self, bojovnik=None):
        bojovnik = bojovnik or self.na_tahu
        return self.nepritel if bojovnik is self.hrac else self.hrac

    def _zapsat(self, text):
        self.log.append(text)

    def _zkontrolovat_konec(self):
        if self.hrac.hp <= 0:
            self.vitez = "nepritel"
        elif self.nepritel.hp <= 0:
            self.vitez = "hrac"
        return self.vitez is not None

    def _zacit_tah(self):
        """Začátek tahu: reset bloku, jed, vynechání tahu, doplnění many a líznutí karet.

        Vrací True, pokud bojovník může hrát.
        """
        b = self.na_tahu
        b.blok = 0

        for jed in b.jed:
            b.prijmout_poskozeni(jed[0])
            jed[1] -= 1
            self._zapsat(f"{b.jmeno} trpí jedem (-{jed[0]} HP).")
        b.jed = [j for j in b.jed if j[1] > 0]
        if self._zkontrolovat_konec():
            return False

        if b.omraceni > 0:
            b.omraceni -= 1
            self._zapsat(f"{b.jmeno} je zmražen a vynechává tah.")
            return False

        b.mana = b.max_mana
        b.lizat(b.velikost_ruky - len(b.ruka))
        return True

    def ukoncit_tah(self):
        """Předá tah protivníkovi (přeskočí všechny, kdo vynechávají tah)."""
        self.na_tahu.odhodit_ruku()
        while self.vitez is None:
            self.na_tahu = self.protivnik()
            if self.na_tahu is self.hrac:
                self.kolo += 1
            if self._zacit_tah():
                break
            self.na_tahu.odhodit_ruku()

    def lze_zahrat(self, karta):
        return self.vitez is None and karta.mana <= self.na_tahu.mana

    def zahrat_kartu(self, index):
        """Zahraje kartu z ruky bojovníka na tahu. Vrátí True, pokud se zahrála."""
        b = self.na_tahu
        if not 0 <= index < len(b.ruka) or not self.lze_zahrat(b.ruka[index]):
            return False

        karta = b.ruka.pop(index)
        b.mana -= karta.mana
        b.odhazovaci.append(karta)
        cil = self.protivnik()
        text = f"{b.jmeno} hraje {karta.nazev}"

        if karta.efekt_typ == "damage":
            ztrata = cil.prijmout_poskozeni(karta.hodnota)
            text += f": {cil.jmeno} ztrácí {ztrata} HP"
            if ztrata < karta.hodnota:
                text += f" (blok pohltil {karta.hodnota - ztrata})"
        elif karta.efekt_typ == "block":
            b.blok += karta.hodnota
            text += f": +{karta.hodnota} blok"
        elif karta.efekt_typ == "heal":
            pred = b.hp
            b.vylecit(karta.hodnota)
            text += f": +{b.hp - pred} HP"
        elif karta.efekt_typ == "debuff" and karta.efekt == "stun":
            cil.omraceni += karta.hodnota
            text += f": {cil.jmeno} vynechá příští tah"
        elif karta.efekt_typ == "debuff" and karta.efekt == "poison":
            cil.jed.append([karta.hodnota, 1])
            text += f": {cil.jmeno} dostane {karta.hodnota} poškození na začátku tahu"

        if karta.odstrani_negativni and b.odstranit_negativni():
            text += ", odstraněn negativní efekt"

        self._zapsat(text + ".")
        self._zkontrolovat_konec()
        return True

    def vybrat_kartu_nepritele(self):
        """Jednoduchá AI: vrátí index karty k zahrání, nebo None (konec tahu)."""
        n, h = self.nepritel, self.hrac
        kandidati = []
        for i, k in enumerate(n.ruka):
            if k.mana > n.mana:
                continue
            if k.efekt_typ == "heal" and n.hp == n.max_hp:
                continue
            if k.efekt == "stun" and h.omraceni > 0:
                continue
            kandidati.append(i)
        if not kandidati:
            return None
        if n.hp <= n.max_hp * 0.4:
            leceni = [i for i in kandidati if n.ruka[i].efekt_typ == "heal"]
            if leceni:
                return leceni[0]
        utoky = [i for i in kandidati if n.ruka[i].efekt_typ == "damage"]
        if utoky and random.random() < 0.7:
            return max(utoky, key=lambda i: n.ruka[i].hodnota)
        return random.choice(kandidati)

    def krok_nepritele(self):
        """Jedna akce nepřítele: zahraje kartu, nebo ukončí tah. Vrátí True, pokud hrál kartu."""
        index = self.vybrat_kartu_nepritele()
        if index is None:
            self.ukoncit_tah()
            return False
        self.zahrat_kartu(index)
        return True


def spocitat_skore(zbyva_hp, kolo):
    """Skóre za vítězství: víc životů a rychlejší výhra = víc bodů."""
    return max(10, 100 + zbyva_hp * 5 - kolo * 10)


def vytvorit_souboj(jmeno, postup, balicek_hrace, nepritel, balicek_nepritele):
    """Sestaví souboj z řádků databáze (postup hráče, nepřítel a jejich balíčky)."""
    hrac = Bojovnik(jmeno, postup["max_hp"], postup["mana"], postup["max_karet_v_ruce"],
                    rozbalit_balicek(balicek_hrace))
    protivnik = Bojovnik(nepritel["jmeno"], nepritel["hp"], nepritel["mana"],
                         nepritel["karet_v_ruce"], rozbalit_balicek(balicek_nepritele))
    return Souboj(hrac, protivnik)
