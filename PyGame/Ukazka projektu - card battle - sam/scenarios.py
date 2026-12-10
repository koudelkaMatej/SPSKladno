
import pygame
import settings as st


def _zalomit(text, font, max_sirka):
    """Rozdělí text na řádky tak, aby se vešly do dané šířky."""
    radky = []
    for odstavec in text.split("\n"):
        if not odstavec.strip():
            radky.append("")
            continue
        radek = ""
        for slovo in odstavec.split():
            zkouska = f"{radek} {slovo}".strip()
            if font.size(zkouska)[0] <= max_sirka:
                radek = zkouska
            else:
                if radek:
                    radky.append(radek)
                radek = slovo
        if radek:
            radky.append(radek)
    return radky


def cutscene(screen, scenes):
    """Zobrazí postupně všechny scény příběhu."""
    clock = pygame.time.Clock()
    sirka, vyska = screen.get_size()
    # Fonty ze settings
    font_title, font_text, font_hint = st.get_fonts(vyska)
    # Panel - okno pro příběh
    panel_rect = pygame.Rect(
        sirka // 10,
        vyska // 8,
        sirka * 8 // 10,
        vyska * 3 // 4
    )
    # Oblast pro text v okně
    text_rect = pygame.Rect(
        panel_rect.left + st.PANEL_PADDING,
        panel_rect.top + vyska // 5,
        panel_rect.width - st.PANEL_PADDING * 2,
        panel_rect.height - vyska // 3
    )
    index = 0

    while index < len(scenes):

        # Události
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == pygame.KEYDOWN:

                if event.key == st.KEY_EXIT:
                    return

                if event.key in st.KEY_NEXT:
                    index += 1

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == st.MOUSE_NEXT_BUTTON:
                    index += 1

        if index >= len(scenes):
            break

        title, text = scenes[index]

        # ==========================================
        # POZADÍ A PANEL
        # ==========================================

        screen.fill(st.BACKGROUND_COLOR)

        pygame.draw.rect(
            screen,
            st.PANEL_COLOR,
            panel_rect,
            border_radius=st.PANEL_RADIUS
        )

        pygame.draw.rect(
            screen,
            st.ACCENT_COLOR,
            panel_rect,
            width=st.PANEL_BORDER_WIDTH,
            border_radius=st.PANEL_RADIUS
        )

        # ==========================================
        # NADPIS
        # ==========================================

        title_surface = font_title.render(
            title,
            True,
            st.TITLE_COLOR
        )

        title_rect = title_surface.get_rect(
            centerx=panel_rect.centerx,
            top=panel_rect.top + st.TITLE_TOP_PADDING
        )

        screen.blit(title_surface, title_rect)

        # Oddělovací čára
        pygame.draw.line(
            screen,
            st.ACCENT_COLOR,
            (panel_rect.left + st.PANEL_PADDING, title_rect.bottom + st.TITLE_DIVIDER_GAP),
            (panel_rect.right - st.PANEL_PADDING, title_rect.bottom + st.TITLE_DIVIDER_GAP),
            2
        )

        # ==========================================
        # TEXT PŘÍBĚHU
        # ==========================================

        radky = _zalomit(
            text,
            font_text,
            text_rect.width
        )

        line_height = font_text.get_linesize() + st.TEXT_LINE_SPACING
        total_height = len(radky) * line_height

        # Vertikální vycentrování
        y = text_rect.centery - total_height // 2

        for radek in radky:

            if radek:
                text_surface = font_text.render(
                    radek,
                    True,
                    st.TEXT_COLOR
                )

                text_line_rect = text_surface.get_rect(
                    centerx=text_rect.centerx,
                    top=y
                )

                screen.blit(text_surface, text_line_rect)

            y += line_height

        # ==========================================
        # NÁPOVĚDA
        # ==========================================

        posledni = index == len(scenes) - 1

        if posledni:
            hint_text = "Enter / mezerník / → / klik = dokončit"
        else:
            hint_text = "Enter / mezerník / → / klik = pokračovat"

        hint_surface = font_hint.render(
            hint_text,
            True,
            st.HINT_COLOR
        )

        hint_rect = hint_surface.get_rect(
            centerx=panel_rect.centerx,
            bottom=panel_rect.bottom - st.HINT_BOTTOM_PADDING
        )

        screen.blit(hint_surface, hint_rect)

        # Nápověda pro návrat
        esc_surface = font_hint.render(
            "Esc = zpět do menu",
            True,
            st.HINT_COLOR
        )

        esc_rect = esc_surface.get_rect(
            centerx=panel_rect.centerx,
            top=hint_rect.bottom + st.HINT_LINE_SPACING
        )

        screen.blit(esc_surface, esc_rect)

        # ==========================================
        # ZOBRAZENÍ
        # ==========================================

        pygame.display.flip()

        clock.tick(st.FPS)


def act1_uvod(**kwargs):
    """Vrací seznam stran příběhu jako (nadpis, text)."""

    return [
        ("Začátek cesty",
         f"{kwargs['jmeno']} opustil rodnou vesnici za svítání. V kapse mu cinkalo posledních "
         "pár mincí, u pasu mu visel obnošený meč po otci. Slyšel, že za velkým "
         "lesem leží město, kde se pro statečného bojovníka vždycky najde práce."),

        ("Temný les",
         "Cesta vedla přímo do lesa. Stromy se postupně zavíraly nad hlavou a světlo "
         "sláblo. Ptáci utichli. Bylo slyšet jen křupání větviček pod botami a "
         f"vlastní dech. {kwargs['jmeno']} se nemohl zbavit pocitu, že ho někdo sleduje."),

        ("Přepadení",
         "Uprostřed lesa se najednou zpoza vykotlaného dubu vynořil zavalitý chlap "
         "v potrhaném plášti. V ruce svíral zrezivělý nůž a po tváři se mu rozlil "
         "široký, nepříjemný úsměv. Cesta zpět byla odříznutá."),

        ("Bandita",
         "\"Tak, tak, kohopak to tu máme,\" zavrčel bandita. \"Tudy chodí jen "
         "hlupáci. Vyklop všechno, co máš - peníze, jídlo i ten pěkný meč - a možná "
         "odejdeš po svých!\""),

        ("Rozhodnutí",
         f"{kwargs['jmeno']} sevřel jílec meče. Měl na výběr: vzdát se a přijít o všechno, "
         "co mu zbylo, nebo se postavit banditovi a bojovat o holý život. "
         "Ruka se mu nepatrně chvěla, ale pohled neuhnul.\n\n"
         "Tím začíná tvé dobrodružství..."),
    ]
