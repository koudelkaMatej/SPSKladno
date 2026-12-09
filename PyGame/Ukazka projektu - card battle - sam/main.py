
import pygame
import pygame_menu
import settings as st
import scenarios as scenes
from Player import Player
from Enemy import Enemy
from Enemy_builder import EnemyBuilder
from battle import battle_loop

hrac = None  # Globální proměnná pro hráče, bude inicializována při spuštění nové hry
pygame.init()
print(st.UNICODE_HEALTH_REGEN)
screen = pygame.display.set_mode(
    (st.SCREEN_WIDTH, st.SCREEN_HEIGHT)
)
pygame.display.set_caption("Card Battle RPG")


# -------------------------
# CALLBACKS
# -------------------------

def start_game():
    global hrac
    """Potvrzení jména nového hrdiny a spuštění úvodního příběhu."""
    jmeno = name_input.get_value().strip()

    if not jmeno:
        name_warning.set_title("Zadej prosím jméno hrdiny!")
        return

    name_warning.set_title("")
    name_input.set_value("")
    print(f"Nová hra - hrdina: {jmeno}")
    hrac = Player(jmeno)
    bandit = EnemyBuilder("Bandita").set_health(20).set_mana(9).set_speed(2).set_level(1).set_experience(15).build()
    scenes.cutscene(screen,scenes.act1_uvod(jmeno=jmeno))
    battle_loop(screen, player=hrac, enemy=bandit)
    game_loop()
    # Po skončení příběhu se vrátíme do hlavního menu


def continue_game():
    """Zatím nic nedělá."""
    pass


def update_menu_size():
    """Aktualizuje velikost všech menu podle aktuální obrazovky."""

    for menu in (main_menu, settings_menu, new_game_menu):
        menu.resize(
            st.SCREEN_WIDTH,
            st.SCREEN_HEIGHT,
            screen_dimension=(st.SCREEN_WIDTH, st.SCREEN_HEIGHT),
            recursive=True
        )



def change_resolution(value, resolution):
    global screen
    print(f"Rozlišení: {resolution}")
    
    # Aktualizace nastavení
    st.SCREEN_WIDTH, st.SCREEN_HEIGHT = resolution
    
    # Aktualizace všech hodnot závislých na rozlišení
    updated_values = st.update_resolution_dependent_values()
    st.PLAYER_BASE_X_POSITION = updated_values['PLAYER_BASE_X_POSITION']
    st.PLAYER_BASE_Y_POSITION = updated_values['PLAYER_BASE_Y_POSITION']
    st.BANDIT_BASE_X_POSITION = updated_values['BANDIT_BASE_X_POSITION']
    st.BANDIT_BASE_Y_POSITION = updated_values['BANDIT_BASE_Y_POSITION']
    st.CARD_START_Y = updated_values['CARD_START_Y']
    st.BATTLE_HERO_STATS_PANEL_HEIGHT = updated_values['BATTLE_HERO_STATS_PANEL_HEIGHT']
    
    # Grafy se počítají dynamicky přes funkce, takže je nemusíme aktualizovat tady
    # st.MANA_BAR_START_X = updated_values['MANA_BAR_START_X']
    # st.HEALTH_BAR_START_X = updated_values['HEALTH_BAR_START_X']
    # st.BLOCK_BAR_START_X = updated_values['BLOCK_BAR_START_X']
    
    # Přescaluj všechny karty
    rescale_all_cards()
    
    # Změna velikosti okna
    screen = pygame.display.set_mode(resolution)
    update_menu_size()

def rescale_all_cards():
    """Přescaluje všechny karty podle nového rozlišení."""
    from Card import base_cards
    for card in base_cards:
        card.rescale_image()

def change_volume(value):
    print(f"Hlasitost: {value} %")

# -------------------------
# SETTINGS MENU
# -------------------------

settings_menu = pygame_menu.Menu(
    "Nastavení",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme = st.THEME_SOLARIZED_DARK
)
settings_menu.add.selector(
    "Rozlišení: ",
    [   ("1280 x 720", (1280, 720)),
        ("1920 x 1080", (1920, 1080)),
        ("800 x 600", (800, 600))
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
settings_menu.add.button("Zpět",pygame_menu.events.BACK)


# ---------------------------------------------------------------------------
# NEW GAME MENU (vytvoření hrdiny)
# ---------------------------------------------------------------------------

new_game_menu = pygame_menu.Menu(
    "Nový hrdina",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme= st.THEME_SOLARIZED_DARK
)
name_input = new_game_menu.add.text_input(
    "Jméno: ",
    default="",
    maxchar=16,
    input_underline="_"
)
name_warning = new_game_menu.add.label("", font_color=(255, 90, 90))
new_game_menu.add.button("Potvrdit a začít příběh", start_game)
new_game_menu.add.button("Zpět",pygame_menu.events.BACK)


# ---------------------------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------------------------

main_menu = pygame_menu.Menu(
    "Card Battle RPG",
    st.SCREEN_WIDTH,
    st.SCREEN_HEIGHT,
    theme = st.THEME_SOLARIZED_DARK
)
main_menu.add.button("Nová hra", new_game_menu)
main_menu.add.button("Pokračovat", continue_game)
main_menu.add.button("Nastavení",settings_menu)
main_menu.add.button("Konec",pygame_menu.events.EXIT)


# ---------------------------------------------------------------------------
# MAIN LOOP MAIN MENU
# ---------------------------------------------------------------------------

main_menu.mainloop(screen)


# ---------------------------------------------------------------------------
# Hlavní smyčka hry v pygame
# ---------------------------------------------------------------------------



def game_loop():
    """Hlavní herní smyčka."""
    clock = pygame.time.Clock()



    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        screen.fill(st.BACKGROUND_COLOR)

        pygame.display.flip()
        clock.tick(st.FPS)



pygame.quit()
