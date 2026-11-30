
import pygame
import pygame_menu
import settings as st
from battle import spocitat_skore, vytvorit_souboj
from battle_ui import spustit_souboj
from databaze import database as db
from story import spustit_pribeh

db.inicializovat()
pygame.init()

screen = pygame.display.set_mode(
    (st.SCREEN_WIDTH, st.SCREEN_HEIGHT)
)
pygame.display.set_caption("Card Battle RPG")


# -------------------------
# CALLBACKS
# -------------------------

def spustit_boj_s_banditou(uzivatel_id, jmeno):
    """Souboj s banditou; po výhře uloží skóre, zkušenosti a zlato do databáze."""
    postup = db.nacist_postup(uzivatel_id)
    nepritel, balicek_nepritele = db.nacist_nepritele("Bandita")
    souboj = vytvorit_souboj(
        jmeno, postup, db.nacist_balicek_hrace(uzivatel_id), nepritel, balicek_nepritele
    )

    def po_skonceni(souboj):
        if souboj.vitez != "hrac":
            return ["Bandita tě porazil a okradl.", "Zkus to znovu v nové hře."]
        body = spocitat_skore(souboj.hrac.hp, souboj.kolo)
        zlato = db.vylosovat_zlato(nepritel["id"])
        db.ulozit_vyhru(uzivatel_id, body, nepritel["exp"], zlato)
        return [
            f"Skóre: {body} (uloženo do databáze)",
            f"Zkušenosti: +{nepritel['exp']}   Zlato: +{zlato}",
        ]

    spustit_souboj(screen, souboj, po_skonceni)


def start_game():
    """Vytvoření hrdiny (jméno + heslo), úvodní příběh a souboj s banditou."""
    jmeno = name_input.get_value().strip()
    heslo = password_input.get_value()

    if not jmeno:
        name_warning.set_title("Zadej prosím jméno hrdiny!")
        return
    if len(heslo) < 6:
        name_warning.set_title("Heslo musí mít alespoň 6 znaků!")
        return

    uzivatel_id = db.registrovat(jmeno, heslo)
    if uzivatel_id is None:
        name_warning.set_title("Hrdina s tímto jménem už existuje!")
        return

    name_warning.set_title("")
    name_input.set_value("")
    password_input.set_value("")
    print(f"Nová hra - hrdina: {jmeno}")

    if spustit_pribeh(screen, jmeno=jmeno):
        spustit_boj_s_banditou(uzivatel_id, jmeno)

    # Po skončení se vrátíme do hlavního menu
    new_game_menu.full_reset()


def continue_game():
    """Zatím nic nedělá."""
    pass


def update_menu_size():
    """Aktualizuje velikost všech menu podle aktuální obrazovky."""
    width, height = screen.get_size()
    resolution = (width, height)

    for menu in (main_menu, settings_menu, new_game_menu):
        menu.resize(
            width,
            height,
            screen_dimension=resolution,
            recursive=True
        )


def change_resolution(value, resolution):
    global screen

    print(f"Rozlišení: {resolution}")

    # Aktualizace nastavení
    st.SCREEN_WIDTH, st.SCREEN_HEIGHT = resolution

    # Změna velikosti okna
    screen = pygame.display.set_mode(resolution)

    update_menu_size()


def change_fullscreen(value):
    global screen

    if value:
        # Zapnutí fullscreen
        screen = pygame.display.set_mode(
            (0, 0),
            pygame.FULLSCREEN
        )
        print("Fullscreen: Zapnuto")

    else:
        # Návrat do okna
        screen = pygame.display.set_mode(
            (st.SCREEN_WIDTH, st.SCREEN_HEIGHT)
        )
        print("Fullscreen: Vypnuto")

    update_menu_size()


def change_volume(value):
    print(f"Hlasitost: {value} %")


def vytvorit_theme():
    """Vlastní motiv menu v barvách příběhu."""
    theme = pygame_menu.themes.Theme(
        background_color=st.BACKGROUND,
        title_background_color=st.PANEL_COLOR,
        title_font_color=st.TITLE_COLOR,
        title_bar_style=pygame_menu.widgets.MENUBAR_STYLE_SIMPLE,
        widget_font_color=st.TEXT_COLOR,
        selection_color=st.TITLE_COLOR,
        widget_selection_effect=pygame_menu.widgets.HighlightSelection(),
        border_color=st.TITLE_COLOR,
        border_width=2,
        readonly_color=st.HINT_COLOR,
        readonly_selected_color=st.TITLE_COLOR,
        cursor_color=st.TITLE_COLOR,
        cursor_selection_color=(*st.TITLE_COLOR, 120),
        scrollbar_color=st.PANEL_COLOR,
        scrollbar_slider_color=st.TITLE_COLOR,
    )
    return theme


THEME = vytvorit_theme()


# -------------------------
# SETTINGS MENU
# -------------------------

settings_menu = pygame_menu.Menu(
    "Nastavení",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme=THEME
)

settings_menu.add.selector(
    "Rozlišení: ",
    [
        ("1280 x 720", (1280, 720)),
        ("800 x 600", (800, 600)),
        ("1920 x 1080", (1920, 1080))
    ],
    onchange=change_resolution
)

settings_menu.add.range_slider(
    "Hlasitost: ",
    default=50,
    range_values=(0, 100),
    increment=5,
    onchange=change_volume
)

settings_menu.add.toggle_switch(
    "Fullscreen: ",
    default=False,
    onchange=change_fullscreen
)

settings_menu.add.button(
    "Zpět",
    pygame_menu.events.BACK
)


# -------------------------
# NEW GAME MENU (vytvoření hrdiny)
# -------------------------

new_game_menu = pygame_menu.Menu(
    "Nový hrdina",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme=THEME
)

name_input = new_game_menu.add.text_input(
    "Jméno: ",
    default="",
    maxchar=16,
    input_underline="_"
)

password_input = new_game_menu.add.text_input(
    "Heslo: ",
    default="",
    maxchar=32,
    input_underline="_",
    password=True
)

name_warning = new_game_menu.add.label("", font_color=(255, 90, 90))

new_game_menu.add.button("Potvrdit a začít příběh", start_game)

new_game_menu.add.button(
    "Zpět",
    pygame_menu.events.BACK
)


# -------------------------
# MAIN MENU
# -------------------------

main_menu = pygame_menu.Menu(
    "Card Battle RPG",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme=THEME
)

main_menu.add.button("Nová hra", new_game_menu)

main_menu.add.button("Pokračovat ...", continue_game)

main_menu.add.button(
    "Nastavení",
    settings_menu
)

main_menu.add.button(
    "Konec",
    pygame_menu.events.EXIT
)


# -------------------------
# MAIN LOOP
# -------------------------

main_menu.mainloop(screen)

pygame.quit()
