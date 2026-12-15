import pygame
import pygame_menu
import settings as st
import scenarios as scenes
from Battle import Battle
from Player import Player
from Enemy import Enemy
from Card import base_cards
from Enemy_builder import EnemyBuilder

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Slay the Spire Parody")
hrac = None  # Hráč bude vytvořen při spuštění nové hry


def change_resolution(value, resolution):
    """Změní rozlišení hry a aktualizuje měřítko."""
    global screen
    st.SCREEN_WIDTH, st.SCREEN_HEIGHT = resolution
    st.on_change_scale_factor()  # Aktualizace měřítka
    screen = pygame.display.set_mode(resolution)
    update_menu_size()

def update_menu_size():
    """Aktualizuje velikost všech menu podle aktuální obrazovky."""

    for menu in (main_menu, settings_menu, new_game_menu):
        menu.resize(
            st.SCREEN_WIDTH,
            st.SCREEN_HEIGHT,
            screen_dimension=(st.SCREEN_WIDTH, st.SCREEN_HEIGHT),
            recursive=True
        )
    st.update_resolution_dependent_values()  # Aktualizace hodnot závislých na rozlišení

def change_volume(value):
    print(f"Hlasitost: {value} %")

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
    player = Player(jmeno)
    bandit = EnemyBuilder("Bandita").set_health(20).set_mana(9).set_speed(2).set_level(1).set_experience(15).add_item_to_drop("Kladivo").add_card_to_drop(base_cards[0], 1).build()
    scenes.cutscene(screen,scenes.act1_uvod(jmeno=player.name))    # Po skončení příběhu se vrátíme do hlavního menu
    uvodni_boj = Battle(screen, "assets/forrest.png", player, bandit)
    uvodni_boj.start_battle()  # Spuštění úvodního boje
    game_loop()  # start_game()  # Spuštění hlavní herní smyčky



def continue_game():
    """Zatím nic nedělá."""
    pass


# ---------------------------------------------------------------------------
# SETTINGS MENU
# ---------------------------------------------------------------------------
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

main_menu.mainloop(screen)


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
