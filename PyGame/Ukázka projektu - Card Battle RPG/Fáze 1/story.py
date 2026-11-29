"""Úvodní příběh hry - cesta lesem a setkání s banditou."""
import pygame

BACKGROUND = (12, 24, 16)
TEXT_COLOR = (230, 230, 210)
TITLE_COLOR = (240, 200, 90)
HINT_COLOR = (150, 150, 150)
PANEL_COLOR = (20, 40, 28)


def pribeh(jmeno):
    """Vrací seznam stran příběhu jako (nadpis, text)."""
    return [
        ("Začátek cesty",
         f"{jmeno} opustil rodnou vesnici za svítání. V kapse mu cinkalo posledních "
         "pár mincí, u pasu mu visel obnošený meč po otci. Slyšel, že za velkým "
         "lesem leží město, kde se pro statečného bojovníka vždycky najde práce."),
        ("Temný les",
         "Cesta vedla přímo do lesa. Stromy se postupně zavíraly nad hlavou a světlo "
         "sláblo. Ptáci utichli. Bylo slyšet jen křupání větviček pod botami a "
         f"vlastní dech. {jmeno} se nemohl zbavit pocitu, že ho někdo sleduje."),
        ("Přepadení",
         "Uprostřed lesa se najednou zpoza vykotaného dubu vynořil zavalitý chlap "
         "v potrhaném plášti. V ruce svíral zrezivělý nůž a po tváři se mu rozlil "
         "široký, nepříjemný úsměv. Cesta zpět byla odříznutá."),
        ("Bandita",
         "\"Tak, tak, kohopak to tu máme,\" zavrčel bandita. \"Tudy chodí jen "
         "hlupáci. Vyklop všechno, co máš - peníze, jídlo i ten pěkný meč - a možná "
         "odejdeš po svých!\""),
        ("Rozhodnutí",
         f"{jmeno} sevřel jílec meče. Měl na výběr: vzdát se a přijít o všechno, "
         "co mu zbylo, nebo se postavit banditovi a bojovat o holý život. "
         "Ruka se mu nepatrně chvěla, ale pohled neuhnul.\n\n"
         "Tím začíná tvé dobrodružství..."),
    ]


def _zalomit(text, font, max_sirka):
    """Rozdělí text na řádky tak, aby se vešly do dané šířky."""
    radky = []
    for odstavec in text.split("\n"):
        radek = ""
        for slovo in odstavec.split(" "):
            zkouska = f"{radek} {slovo}".strip()
            if font.size(zkouska)[0] <= max_sirka:
                radek = zkouska
            else:
                radky.append(radek)
                radek = slovo
        radky.append(radek)
    return radky


def spustit_pribeh(screen, jmeno):
    """Zobrazí příběh. Enter/mezerník/klik = další strana, Esc = zpět do menu."""
    clock = pygame.time.Clock()
    strany = pribeh(jmeno)
    index = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    index += 1
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                index += 1

        if index >= len(strany):
            return

        sirka, vyska = screen.get_size()
        font_nadpis = pygame.font.SysFont("arial", max(28, vyska // 12), bold=True)
        font_text = pygame.font.SysFont("arial", max(18, vyska // 28))
        font_napoveda = pygame.font.SysFont("arial", max(14, vyska // 40))

        screen.fill(BACKGROUND)
        panel = pygame.Rect(sirka // 10, vyska // 8, sirka * 8 // 10, vyska * 3 // 4)
        pygame.draw.rect(screen, PANEL_COLOR, panel, border_radius=12)
        pygame.draw.rect(screen, TITLE_COLOR, panel, width=2, border_radius=12)

        nadpis, text = strany[index]
        titulek = font_nadpis.render(nadpis, True, TITLE_COLOR)
        screen.blit(titulek, (panel.centerx - titulek.get_width() // 2, panel.top + 20))

        y = panel.top + 40 + titulek.get_height()
        for radek in _zalomit(text, font_text, panel.width - 60):
            screen.blit(font_text.render(radek, True, TEXT_COLOR), (panel.left + 30, y))
            y += font_text.get_linesize() + 4

        posledni = index == len(strany) - 1
        napoveda = "Enter / klik = dokončit   |   Esc = zpět do menu" if posledni \
            else "Enter / klik = pokračovat   |   Esc = zpět do menu"
        h = font_napoveda.render(napoveda, True, HINT_COLOR)
        screen.blit(h, (sirka // 2 - h.get_width() // 2, panel.bottom + 15))

        pygame.display.flip()
        clock.tick(30)
