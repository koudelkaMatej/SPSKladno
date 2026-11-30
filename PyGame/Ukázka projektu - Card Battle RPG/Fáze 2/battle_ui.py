"""Obrazovka souboje (Pygame) - vykreslení, ovládání myší a klávesnicí."""
import os
from functools import lru_cache

import pygame

import settings as st

SLOZKA_KARET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "player_cards_p1")
KROK_NEPRITELE_MS = 1100
HP_COLOR = (200, 60, 60)
HP_BG_COLOR = (60, 25, 25)
MANA_COLOR = (90, 150, 240)
BLOCK_COLOR = (150, 190, 230)
WIN_COLOR = (130, 220, 130)
LOSE_COLOR = (230, 100, 100)


@lru_cache(maxsize=None)
def font(velikost, tucne=False):
    return pygame.font.SysFont("DejaVu Sans", velikost, bold=tucne)


class ObrazkyKaret:
    """Načítá obrázky karet a drží si je přeškálované na požadovanou šířku."""

    def __init__(self):
        self._originaly = {}
        self._skalovane = {}

    def ziskat(self, soubor, sirka):
        klic = (soubor, sirka)
        if klic not in self._skalovane:
            if soubor not in self._originaly:
                cesta = os.path.join(SLOZKA_KARET, soubor)
                self._originaly[soubor] = pygame.image.load(cesta).convert_alpha()
            original = self._originaly[soubor]
            vyska = round(sirka * original.get_height() / original.get_width())
            self._skalovane[klic] = pygame.transform.smoothscale(original, (sirka, vyska))
        return self._skalovane[klic]


def _text(screen, text, velikost, barva, pozice, tucne=False, stred=False):
    povrch = font(velikost, tucne).render(text, True, barva)
    rect = povrch.get_rect(center=pozice) if stred else povrch.get_rect(topleft=pozice)
    screen.blit(povrch, rect)
    return rect


def _panel(screen, rect):
    pygame.draw.rect(screen, st.PANEL_COLOR, rect, border_radius=10)
    pygame.draw.rect(screen, st.TITLE_COLOR, rect, width=2, border_radius=10)


def _hp_bar(screen, rect, hp, max_hp):
    pygame.draw.rect(screen, HP_BG_COLOR, rect, border_radius=6)
    vyplneno = rect.copy()
    vyplneno.width = round(rect.width * hp / max_hp)
    pygame.draw.rect(screen, HP_COLOR, vyplneno, border_radius=6)
    _text(screen, f"{hp} / {max_hp}", max(14, rect.height - 4), st.TEXT_COLOR, rect.center, stred=True)


def _vykreslit_bojovnika(screen, rect, b, ukazat_manu):
    """Panel s jménem, životy, blokem, manou a negativními efekty."""
    _panel(screen, rect)
    pad = rect.height // 8
    v = max(16, rect.height // 6)
    _text(screen, b.jmeno, v + 4, st.TITLE_COLOR, (rect.left + pad, rect.top + pad), tucne=True)
    _hp_bar(screen, pygame.Rect(rect.left + pad, rect.top + pad * 3 + v, rect.width - 2 * pad, v + 4),
            b.hp, b.max_hp)

    radek = []
    if ukazat_manu:
        radek.append((f"Mana {b.mana}/{b.max_mana}", MANA_COLOR))
    radek.append((f"Blok {b.blok}", BLOCK_COLOR))
    if b.omraceni:
        radek.append(("Zmražen", (130, 200, 255)))
    if b.jed:
        radek.append((f"Jed ({sum(j[0] for j in b.jed)})", (140, 220, 80)))
    x = rect.left + pad
    y = rect.bottom - pad - v
    for text, barva in radek:
        r = _text(screen, text, v, barva, (x, y))
        x = r.right + pad * 2


def _rozlozeni_ruky(pocet, sirka, vyska):
    """Obdélníky karet v ruce, vycentrované u spodního okraje."""
    cw = int(sirka * 0.18)
    ch = round(cw * 342 / 512)
    mezera = int(sirka * 0.01)
    celkem = pocet * cw + (pocet - 1) * mezera
    x0 = (sirka - celkem) // 2
    y = vyska - ch - int(vyska * 0.03)
    return [pygame.Rect(x0 + i * (cw + mezera), y, cw, ch) for i in range(pocet)]


def _vykreslit_ruku(screen, souboj, obrazky, rects, hover):
    ruka = souboj.hrac.ruka
    hraje_hrac = souboj.na_tahu is souboj.hrac and souboj.vitez is None
    for i, (karta, rect) in enumerate(zip(ruka, rects)):
        if i == hover:
            continue
        screen.blit(obrazky.ziskat(karta.obrazek, rect.width), rect)
        if not (hraje_hrac and souboj.lze_zahrat(karta)):
            stin = pygame.Surface(rect.size, pygame.SRCALPHA)
            stin.fill((0, 0, 0, 130))
            screen.blit(stin, rect)
        _text(screen, str(i + 1), max(12, rect.height // 9), st.HINT_COLOR,
              (rect.centerx, rect.top - rect.height // 10), stred=True)

    if hover is not None:
        # Zvětšený náhled karty pod kurzorem, aby byl text čitelný i na malém rozlišení
        rect = rects[hover]
        sirka = int(rect.width * 1.45)
        img = obrazky.ziskat(ruka[hover].obrazek, sirka)
        nahled = img.get_rect(midbottom=(rect.centerx, rect.bottom))
        nahled.clamp_ip(screen.get_rect())
        screen.blit(img, nahled)
        pygame.draw.rect(screen, st.TITLE_COLOR, nahled, width=3, border_radius=10)


def _vykreslit_log(screen, souboj, rect):
    radky = souboj.log[-4:]
    v = max(14, rect.height // 6)
    for i, text in enumerate(radky):
        barva = st.TEXT_COLOR if i == len(radky) - 1 else st.HINT_COLOR
        _text(screen, text, v, barva, (rect.centerx, rect.top + v + i * (v + 8)), stred=True)


def _vykreslit_vysledek(screen, souboj, radky):
    sirka, vyska = screen.get_size()
    stin = pygame.Surface((sirka, vyska), pygame.SRCALPHA)
    stin.fill((0, 0, 0, 170))
    screen.blit(stin, (0, 0))
    rect = pygame.Rect(0, 0, int(sirka * 0.5), int(vyska * 0.42))
    rect.center = (sirka // 2, vyska // 2)
    _panel(screen, rect)
    vyhra = souboj.vitez == "hrac"
    _text(screen, "Vítězství!" if vyhra else "Porážka", int(vyska * 0.07),
          WIN_COLOR if vyhra else LOSE_COLOR, (rect.centerx, rect.top + rect.height * 0.2),
          tucne=True, stred=True)
    v = max(16, int(vyska * 0.032))
    for i, text in enumerate(radky):
        _text(screen, text, v, st.TEXT_COLOR, (rect.centerx, rect.top + rect.height * 0.42 + i * (v + 10)),
              stred=True)
    _text(screen, "Enter / klik = pokračovat", max(14, v - 4), st.HINT_COLOR,
          (rect.centerx, rect.bottom - rect.height * 0.1), stred=True)


def spustit_souboj(screen, souboj, po_skonceni=None):
    """Hlavní smyčka souboje.

    po_skonceni(souboj) se zavolá jednou po konci souboje (např. uložení skóre do DB)
    a vrátí seznam textů pro obrazovku výsledku. Vrací souboj.vitez ("hrac"/"nepritel")
    nebo None, pokud hráč souboj opustil klávesou Esc.
    """
    clock = pygame.time.Clock()
    obrazky = ObrazkyKaret()
    dalsi_akce = pygame.time.get_ticks() + KROK_NEPRITELE_MS
    radky_vysledku = None

    while True:
        sirka, vyska = screen.get_size()
        rects = _rozlozeni_ruky(len(souboj.hrac.ruka), sirka, vyska)
        tlacitko = pygame.Rect(int(sirka * 0.62), int(vyska * 0.46), int(sirka * 0.2), int(vyska * 0.09))
        mys = pygame.mouse.get_pos()
        hover = next((i for i, r in enumerate(rects) if r.collidepoint(mys)), None)
        hraje_hrac = souboj.na_tahu is souboj.hrac and souboj.vitez is None

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if souboj.vitez is not None:
                if (event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER,
                                                                  pygame.K_SPACE, pygame.K_ESCAPE)) \
                        or (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                    return souboj.vitez
                continue

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None
                if hraje_hrac:
                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                        souboj.ukoncit_tah()
                        dalsi_akce = pygame.time.get_ticks() + KROK_NEPRITELE_MS
                    elif pygame.K_1 <= event.key <= pygame.K_9:
                        souboj.zahrat_kartu(event.key - pygame.K_1)

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and hraje_hrac:
                if tlacitko.collidepoint(event.pos):
                    souboj.ukoncit_tah()
                    dalsi_akce = pygame.time.get_ticks() + KROK_NEPRITELE_MS
                elif hover is not None:
                    souboj.zahrat_kartu(hover)

        if souboj.vitez is None and souboj.na_tahu is souboj.nepritel \
                and pygame.time.get_ticks() >= dalsi_akce:
            souboj.krok_nepritele()
            dalsi_akce = pygame.time.get_ticks() + KROK_NEPRITELE_MS

        if souboj.vitez is not None and radky_vysledku is None:
            radky_vysledku = po_skonceni(souboj) if po_skonceni else []

        screen.fill(st.BACKGROUND)
        _text(screen, f"Kolo {souboj.kolo} - " + ("tvůj tah" if hraje_hrac else f"tah: {souboj.na_tahu.jmeno}"),
              max(16, int(vyska * 0.035)), st.TITLE_COLOR, (int(sirka * 0.02), int(vyska * 0.02)), tucne=True)
        _vykreslit_bojovnika(screen, pygame.Rect(int(sirka * 0.32), int(vyska * 0.03),
                                                 int(sirka * 0.36), int(vyska * 0.18)),
                             souboj.nepritel, ukazat_manu=True)
        _vykreslit_log(screen, souboj, pygame.Rect(int(sirka * 0.1), int(vyska * 0.24),
                                                   int(sirka * 0.8), int(vyska * 0.17)))
        _vykreslit_bojovnika(screen, pygame.Rect(int(sirka * 0.04), int(vyska * 0.43),
                                                 int(sirka * 0.38), int(vyska * 0.18)),
                             souboj.hrac, ukazat_manu=True)

        barva = st.TITLE_COLOR if hraje_hrac else st.HINT_COLOR
        pygame.draw.rect(screen, st.PANEL_COLOR, tlacitko, border_radius=8)
        pygame.draw.rect(screen, barva, tlacitko, width=2, border_radius=8)
        _text(screen, "Konec tahu", max(16, int(vyska * 0.035)), barva, tlacitko.center, stred=True)
        _text(screen, f"Balíček: {len(souboj.hrac.lizaci)}   Odhozené: {len(souboj.hrac.odhazovaci)}",
              max(12, int(vyska * 0.025)), st.HINT_COLOR, (int(sirka * 0.04), int(vyska * 0.62)))
        _text(screen, "Klik / 1-5 = zahrát kartu   Enter = konec tahu   Esc = odejít",
              max(12, int(vyska * 0.025)), st.HINT_COLOR, (sirka // 2, int(vyska * 0.655)), stred=True)

        _vykreslit_ruku(screen, souboj, obrazky, rects, hover if hraje_hrac else None)

        if souboj.vitez is not None:
            _vykreslit_vysledek(screen, souboj, radky_vysledku)

        pygame.display.flip()
        clock.tick(30)
