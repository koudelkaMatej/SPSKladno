"""Automatizované testy: logika souboje a databáze. Spuštění: python -m unittest discover -s tests"""
import os
import random
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from battle import Bojovnik, Karta, Souboj, spocitat_skore, vytvorit_souboj  # noqa: E402
from databaze import database as db  # noqa: E402


def karta(nazev, mana, efekt_typ, hodnota, efekt=None, odstrani=False, cil="jeden"):
    return Karta(0, nazev, "test", mana, efekt_typ, hodnota, cil, efekt, odstrani, "", None)


def souboj_s_rukami(ruka_hrace, ruka_nepritele=(), hp_hrace=50, hp_nepritele=30):
    """Souboj s předem danými kartami v ruce (balíčky jsou prázdné)."""
    hrac = Bojovnik("Hrdina", hp_hrace, 5, 5, [])
    nepritel = Bojovnik("Bandita", hp_nepritele, 3, 3, [])
    s = Souboj(hrac, nepritel)
    hrac.ruka = list(ruka_hrace)
    hrac.mana = hrac.max_mana
    nepritel.ruka = list(ruka_nepritele)
    return s


class TestSouboj(unittest.TestCase):
    def test_blok_pohlti_poskozeni_a_mana_se_odecte(self):
        s = souboj_s_rukami([karta("Zeď", 2, "block", 4)])
        s.zahrat_kartu(0)
        self.assertEqual((s.hrac.blok, s.hrac.mana), (4, 3))
        s.hrac.prijmout_poskozeni(6)
        self.assertEqual((s.hrac.blok, s.hrac.hp), (0, 48))

    def test_nelze_zahrat_kartu_bez_many(self):
        s = souboj_s_rukami([karta("Drahá", 6, "damage", 9)])
        self.assertFalse(s.zahrat_kartu(0))
        self.assertEqual(s.nepritel.hp, 30)

    def test_zamrznuti_prepoji_tah_zpet_na_hrace(self):
        s = souboj_s_rukami([karta("Zamrznutí", 1, "debuff", 1, efekt="stun")])
        s.zahrat_kartu(0)
        s.ukoncit_tah()
        self.assertIs(s.na_tahu, s.hrac)
        self.assertEqual(s.nepritel.omraceni, 0)

    def test_jed_ubira_zivoty_na_zacatku_tahu(self):
        s = souboj_s_rukami([karta("Plyn", 2, "debuff", 1, efekt="poison")])
        s.zahrat_kartu(0)
        s.ukoncit_tah()
        self.assertEqual(s.nepritel.hp, 29)
        self.assertEqual(s.nepritel.jed, [])

    def test_leceni_odstrani_jed_a_nepresahne_max_hp(self):
        s = souboj_s_rukami([karta("Esence", 3, "heal", 6, odstrani=True)], hp_hrace=50)
        s.hrac.hp = 47
        s.hrac.jed = [[1, 1]]
        s.zahrat_kartu(0)
        self.assertEqual((s.hrac.hp, s.hrac.jed), (50, []))

    def test_smrt_nepritele_ukonci_souboj_vyhrou(self):
        s = souboj_s_rukami([karta("Úder", 2, "damage", 5)], hp_nepritele=5)
        s.zahrat_kartu(0)
        self.assertEqual(s.vitez, "hrac")

    def test_ai_nepritele_nehraje_kartu_bez_many(self):
        s = souboj_s_rukami([], [karta("Drahá", 4, "damage", 9)])
        s.nepritel.mana = 3
        self.assertIsNone(s.vybrat_kartu_nepritele())

    def test_skore_roste_se_zbylymi_zivoty(self):
        self.assertGreater(spocitat_skore(40, 5), spocitat_skore(10, 5))
        self.assertGreater(spocitat_skore(30, 3), spocitat_skore(30, 9))


class TestDatabaze(unittest.TestCase):
    def setUp(self):
        self._puvodni = db.DB_PATH
        self._slozka = tempfile.TemporaryDirectory()
        db.DB_PATH = os.path.join(self._slozka.name, "test.db")
        db.inicializovat()

    def tearDown(self):
        db.DB_PATH = self._puvodni
        self._slozka.cleanup()

    def test_registrace_a_prihlaseni(self):
        uid = db.registrovat("Karel", "tajne123")
        self.assertIsNotNone(uid)
        self.assertEqual(db.prihlasit("Karel", "tajne123"), uid)
        self.assertIsNone(db.prihlasit("Karel", "spatne"))
        self.assertIsNone(db.registrovat("Karel", "jine"))

    def test_novy_hrac_ma_vychozich_9_karet(self):
        uid = db.registrovat("Karel", "tajne123")
        radky = db.nacist_balicek_hrace(uid)
        self.assertEqual(sum(r["pocet"] for r in radky), 9)

    def test_souboj_se_sestavi_z_databaze_a_bandita_je_slabsi(self):
        uid = db.registrovat("Karel", "tajne123")
        nepritel, karty_nepritele = db.nacist_nepritele("Bandita")
        s = vytvorit_souboj("Karel", db.nacist_postup(uid), db.nacist_balicek_hrace(uid),
                            nepritel, karty_nepritele)
        self.assertEqual(len(s.hrac.lizaci) + len(s.hrac.ruka), 9)
        self.assertEqual(len(s.nepritel.lizaci) + len(s.nepritel.ruka), 9)
        self.assertLess(s.nepritel.max_hp, s.hrac.max_hp)
        self.assertLess(s.nepritel.max_mana, s.hrac.max_mana)

    def test_vyhra_se_zapise_do_skore_a_postupu(self):
        uid = db.registrovat("Karel", "tajne123")
        db.ulozit_vyhru(uid, 150, 80, 40)
        postup = db.nacist_postup(uid)
        self.assertEqual((postup["skore"], postup["exp"], postup["zlato"]), (150, 80, 40))
        self.assertEqual(db.zebricek()[0]["jmeno"], "Karel")

    def test_nahodne_souboje_vzdy_skonci(self):
        """Hráč hraje náhodně, bandita pomocí AI - souboj nesmí uvíznout ani spadnout."""
        uid = db.registrovat("Karel", "tajne123")
        nepritel, karty_n = db.nacist_nepritele("Bandita")
        for seed in range(30):
            random.seed(seed)
            s = vytvorit_souboj("Karel", db.nacist_postup(uid), db.nacist_balicek_hrace(uid),
                                nepritel, karty_n)
            for _ in range(500):
                if s.vitez:
                    break
                if s.na_tahu is s.hrac:
                    hratelne = [i for i, k in enumerate(s.hrac.ruka) if s.lze_zahrat(k)]
                    if hratelne:
                        s.zahrat_kartu(random.choice(hratelne))
                    else:
                        s.ukoncit_tah()
                else:
                    s.krok_nepritele()
            self.assertIsNotNone(s.vitez, f"seed {seed}")


if __name__ == "__main__":
    unittest.main()
