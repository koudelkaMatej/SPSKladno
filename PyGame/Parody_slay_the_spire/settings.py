import pygame
import pygame_menu
from enum import Enum
REFERENCE_SCREEN_WIDTH = 1280
REFERENCE_SCREEN_HEIGHT = 720


def on_change_scale_factor():
    """Vypočítá měřítko na základě referenční hodnoty a aktuálního rozměru obrazovky."""
    global scale_factor
    scale_factor = (SCREEN_WIDTH / REFERENCE_SCREEN_WIDTH, SCREEN_HEIGHT / REFERENCE_SCREEN_HEIGHT)


# ==================================================
# FUNKCE PRO DYNAMICKÉ PŘIZPŮSOBENÍ
# ==================================================

def get_scale_factor():
    """Vrací koeficient pro škálování vzhledem k referenčnímu rozlišení."""
    # Používáme průměr z obou rozměrů aby se proporce zachovaly
    width_factor = SCREEN_WIDTH / REFERENCE_SCREEN_WIDTH #0,625
    height_factor = SCREEN_HEIGHT / REFERENCE_SCREEN_HEIGHT
    return (width_factor + height_factor) / 2


def get_player_scale():
    """Vrací optimální scale pro hráče v závislosti na rozlišení."""
    return PLAYER_SCALE_REFERENCE * get_scale_factor()


def get_scaled_value(reference_value):
    """Přizpůsobí jakoukoli hodnotu na základě měřítka rozlišení."""
    return reference_value * get_scale_factor()


def get_card_position_y():
    """Vrací Y pozici pro karty (automaticky přizpůsobená)."""
    return SCREEN_HEIGHT * 0.9125


def get_stats_panel_height():
    """Vrací výšku panelu se staty hráče."""
    return SCREEN_HEIGHT * 0.07


def get_scaled_position(reference_x_ratio, reference_y_ratio):
    """Vrací (x, y) pozici na základě procent z rozlišení."""
    return (SCREEN_WIDTH * reference_x_ratio, SCREEN_HEIGHT * reference_y_ratio)


def get_card_start_x():
    """Vrací počáteční X pro karty."""
    return get_scaled_value(10)  # Originální 10 pixelů


def get_card_spacing():
    """Vrací spacing mezi kartami."""
    return get_scaled_value(10)  # Originální 10 pixelů


def get_health_bar_x():
    """Vrací X pozici pro health bar."""
    return REFERENCE_HEALTH_BAR_START_X * get_scale_factor()


def get_mana_bar_x():
    """Vrací X pozici pro mana bar."""
    return REFERENCE_MANA_BAR_START_X * get_scale_factor()


def get_block_bar_x():
    """Vrací X pozici pro block/armor bar."""
    return REFERENCE_BLOCK_BAR_START_X * get_scale_factor()

def update_resolution_dependent_values():
    print(SCREEN_WIDTH, SCREEN_HEIGHT)
    """Aktualizuje všechny hodnoty závislé na rozlišení.
    Volejte tuto funkci po změně SCREEN_WIDTH a SCREEN_HEIGHT."""
    # Globální proměnné se nemění přímo, ale vrací se aktualizované hodnoty
    # Místo toho si jednoduše přečteme aktuální SCREEN_WIDTH a SCREEN_HEIGHT
    PLAYER_BASE_X_POSITION =  SCREEN_WIDTH * PLAYER_X_RATIO
    PLAYER_BASE_Y_POSITION = SCREEN_HEIGHT * PLAYER_Y_RATIO
    BANDIT_BASE_X_POSITION = SCREEN_WIDTH * BANDIT_X_RATIO
    BANDIT_BASE_Y_POSITION = SCREEN_HEIGHT * BANDIT_Y_RATIO
    CARD_START_Y = SCREEN_HEIGHT * 0.9125
    BATTLE_HERO_STATS_PANEL_HEIGHT = SCREEN_HEIGHT * 0.07 # type: ignore
    MANA_BAR_START_X = get_mana_bar_x()
    HEALTH_BAR_START_X = get_health_bar_x()
    BLOCK_BAR_START_X = get_block_bar_x()
    PLAYER_SCALE = get_player_scale()


scale_factor = (1.0, 1.0)  # Výchozí měřítko (1.0 znamená žádné měřítko)

SCREEN_WIDTH = REFERENCE_SCREEN_WIDTH
SCREEN_HEIGHT = REFERENCE_SCREEN_HEIGHT

# ==================================================
# VÝBĚR KATEGORIE PŘEDMĚTŮ
# ==================================================
class ItemCategory(Enum):
    """Kategorie předmětů, které mohou být vybaveny hráčem."""
    HELMET = "Prilba"
    EARRINGS = "Naušnice"
    NECKLACE = "Náhrdelník"
    CLOAK = "Plášť"
    ARMOR = "Zbroj"
    LEFT_HAND = "Levá ruka"
    RIGHT_HAND = "Pravá ruka"
    TWO_HANDED = "Obouruka"
    GLOVES = "Rukavice"
    PANTS = "Kalhoty"
    BOOTS = "Boty"



# ==================================================
# VÝBĚR EFEKTŮ
# ==================================================

class EffectType(Enum):
    """Typy efektů, které mohou být aplikovány na hráče nebo karty."""
    STUN = "stun"
    SILENCE = "ticho"
    BURN = "popálení"
    NEGATE_DEBUFF = "negace debufu"
    POISON = "jed"
    SLOW = "pomalý"
    FREEZE = "zmrazení"
    HEAL = "léčení"
    ATTACK = "utok"
    DEFENSE = "obrana"
    AREA_ATTACK = "AOE útok"


# ==================================================
# PLAYER STATS
# ==================================================

PLAYER_HEALTH = 100
PLAYER_MANA = 3
PLAYER_SPEED = 5
PLAYER_LEVEL = 1
PLAYER_EXPERIENCE = 0
PLAYER_EXPERIENCE_TO_LEVEL_UP = 100
PLAYER_EXPERIENCE_TO_LEVEL_UP_INCREMENT = 50
PLAYER_MAX_INVENTORY_SIZE = 20
PLAYER_MAX_DECK_SIZE = 20
PLAYER_BASE_ARMOR = 0
PLAYER_BASE_ARMOR_MAX = 10
PLAYER_MAX_HAND_SIZE = 3  # Maximum number of cards in hand
PLAYER_MANA_REGENERATION_RATE = 1  # Mana regenerates by 1 point per turn
PLAYER_BASE_CARD_PATH = "assets/cards/base/"  # Base path for card images
PLAYER_STARTING_GOLD = 10  # Starting gold for the player
PLAYER_IMAGES_PATH = "assets/hero/"
PLAYER_SCALE_REFERENCE = 1  # Scale na referenčním rozlišení
PLAYER_SCALE = get_player_scale()  # Dynamicky vypočítané měřítko hráče
PLAYER_ANIMATION_SPEED = 140  # milliseconds per frame


# Relativní pozice (procenta z rozlišení)
PLAYER_X_RATIO = 0.3
PLAYER_Y_RATIO = 0.86
BANDIT_X_RATIO = 0.7
BANDIT_Y_RATIO = 0.86

# Dynamické pozice - vypočítávají se níže
PLAYER_BASE_X_POSITION = SCREEN_WIDTH * PLAYER_X_RATIO
PLAYER_BASE_Y_POSITION = SCREEN_HEIGHT * PLAYER_Y_RATIO
BANDIT_BASE_X_POSITION = SCREEN_WIDTH * BANDIT_X_RATIO
BANDIT_BASE_Y_POSITION = SCREEN_HEIGHT * BANDIT_Y_RATIO

BANDIT_IMAGES_PATH = "assets/bandit/"



# ==================================================
# BAREVNÁ PALETA – SOLARIZED DARK
# ==================================================

BACKGROUND_COLOR = (0, 43, 54)          # #002B36
PANEL_COLOR = (7, 54, 66)               # #073642
TEXT_COLOR = (253, 246, 227)            # #FDF6E3
TITLE_COLOR = (181, 137, 0)             # #B58900
ACCENT_COLOR = (38, 139, 210)           # #268BD2
BLOCK_COLOR = (108, 125, 135)           # #6C7D87
HINT_COLOR = (131, 148, 150)            # #839496
PLAYER_HEALTH_80_COLOR = (220, 50, 47)  # #DC322F
PLAYER_HEALTH_50_COLOR = (203, 75, 22)  # #CB4B16
PLAYER_HEALTH_20_COLOR = (211, 54, 130) # #D33682

# ==================================================
# FONTY
# ==================================================
FONT_NAME = "dejavusans"

# Nadpis
FONT_TITLE_MIN = 28
FONT_TITLE_DIVISOR = 12

# Běžný text
FONT_TEXT_MIN = 18
FONT_TEXT_DIVISOR = 28

# Nápověda
FONT_HINT_MIN = 14
FONT_HINT_DIVISOR = 40

FONT_TITLE_BOLD = True
FONT_HINT_ITALIC = True

def get_fonts(screen_height):
    """Vrátí fonty pro nadpis, text a nápovědu podle výšky obrazovky."""
    title_size = max(FONT_TITLE_MIN, screen_height // FONT_TITLE_DIVISOR)
    text_size = max(FONT_TEXT_MIN, screen_height // FONT_TEXT_DIVISOR)
    hint_size = max(FONT_HINT_MIN, screen_height // FONT_HINT_DIVISOR)

    font_title = pygame.font.SysFont(FONT_NAME, title_size, bold=FONT_TITLE_BOLD)
    font_text = pygame.font.SysFont(FONT_NAME, text_size)
    font_hint = pygame.font.SysFont(FONT_NAME, hint_size, italic=FONT_HINT_ITALIC)

    return font_title, font_text, font_hint

# ==================================================
# UNICODE SYMBOLY
# ==================================================
UNICODE_POISON = "\u2620\uFE0E"  # ☠ # zelena lebka
UNICODE_SLOW = "\u231B"    # ⌛
UNICODE_STUN = "\u26A1"    # ⚡
UNICODE_BURN = "\uD83D\uDD25"  # 🔥
UNICODE_FREEZE = "\u2744"  # ❄
UNICODE_ARMOR = "\U0001F6E1"  # ⛨
UNICODE_HEALTH_REGEN = "\u271A"     # ✚
UNICODE_HEART = "\u2764"   # ❤
UNICODE_MANA = "\u2728"    # ✨
UNICODE_MANA_REGEN = "\u267B"       # ♻ Mana regeneration
UNICODE_HASTE = "\u27A4"            # ➤ Increased speed
UNICODE_FIRE_RESISTANCE = "\u2742"  # ❂ Burn immunity / fire resistance
# ==================================================
# EFFECT ICONS
# ==================================================

EFFECT_ICONS = {
    EffectType.POISON: UNICODE_POISON,
    EffectType.SLOW: UNICODE_SLOW,
    EffectType.STUN: UNICODE_STUN,
    EffectType.BURN: UNICODE_BURN,
    EffectType.FREEZE: UNICODE_FREEZE,
    EffectType.HEAL: UNICODE_HEALTH_REGEN,
    EffectType.DEFENSE: UNICODE_ARMOR,
    EffectType.NEGATE_DEBUFF: "\u2716",  # ✖ Neg
}



# ==================================================
# UNICODE BARVY
# ==================================================

EFFECT_COLOR_MAPPING = {
    EffectType.POISON: (150, 220, 50),       # jedovatě zelená #94DC32
    EffectType.SLOW: (255, 220, 50),         # žlutá #FFDC32
    EffectType.STUN: (255, 220, 50),         # žlutá #FFDC32
    EffectType.BURN: (255, 70, 40),          # červená #FF4628
    EffectType.FREEZE: (100, 220, 255),      # ledově modrá #64DCFF
    EffectType.HEAL: (80, 220, 100),         # zelená #50DC64
    EffectType.DEFENSE: (108, 125, 135),     # šedá #6C7D87
    EffectType.NEGATE_DEBUFF: (255, 140, 50) # oranžová #FF8C32

}
COLOR_HEALTH_REGEN = (80, 220, 100)  # zelená #80DC64
COLOR_MANA_REGEN = (80, 150, 255)   # modrá #5096FF
COLOR_HASTE = (255, 220, 50)        # žlutá #FFDC32
COLOR_FIRE_IMMUNITY = (255, 140, 50) # oranžová #FF8C32
COLOR_POISON = (150, 220, 50)       # jedovatě zelená #94DC32
COLOR_BURN = (255, 70, 40)          # červená #FF4628
COLOR_FREEZE = (100, 220, 255)      # ledově modrá #64DCFF


# ==================================================
# VZHLED PANELŮ
# ==================================================

PANEL_RADIUS = 15
PANEL_BORDER_WIDTH = 2
PANEL_PADDING = 30

TITLE_TOP_PADDING = 25
TITLE_DIVIDER_GAP = 20

TEXT_LINE_SPACING = 6

HINT_BOTTOM_PADDING = 40
HINT_LINE_SPACING = 3

# Referenční X pozice pro grafy (v pixelech na 1280x720)
REFERENCE_HEALTH_BAR_START_X = 19.2      # REFERENCE_WIDTH * 0.015
REFERENCE_MANA_BAR_START_X = 275.2       # REFERENCE_WIDTH * 0.215
REFERENCE_BLOCK_BAR_START_X = 531.2      # REFERENCE_WIDTH * 0.415

BATTLE_HERO_STATS_PANEL_HEIGHT = SCREEN_HEIGHT * 0.07 * scale_factor[1]  # Výška panelu pro zobrazení statistik hrdiny

# ==================================================
# KARTY SETTINGS
# ==================================================
CARD_SCALE_X = 0.45
CARD_SCALE_Y = 0.5
CARD_BACK_IMAGE_PATH = "cards/back.png"
CARD_START_X = 10
CARD_START_Y = SCREEN_HEIGHT * 0.9125  # BATTLE_HERO_STATS_PANEL_HEIGHT + 10
CARD_SPACING = 10
CARD_HIGHLIGHT_COLOR = (255, 255, 0)  # Žlutá barva pro zvýraznění karty
CARD_HIGHLIGHT_BORDER_WIDTH = 5  # Šířka ohraničení zvýrazněné karty


# ==================================================
# OVLÁDÁNÍ
# ==================================================

FPS = 30

KEY_EXIT = pygame.K_ESCAPE

KEY_NEXT = {
    pygame.K_RETURN,
    pygame.K_KP_ENTER,
    pygame.K_SPACE,
    pygame.K_RIGHT
}


MOUSE_NEXT_BUTTON = 1


# ==================================================
# TÉMA PYGAME-MENU
# ==================================================

THEME_SOLARIZED_DARK = pygame_menu.themes.THEME_SOLARIZED.copy()

# Nastavení pozadí a barev
THEME_SOLARIZED_DARK.background_color = BACKGROUND_COLOR
THEME_SOLARIZED_DARK.title_background_color = PANEL_COLOR
# Nastavení fontů a barev textu
THEME_SOLARIZED_DARK.title_font_color = TITLE_COLOR
THEME_SOLARIZED_DARK.widget_font_color = TEXT_COLOR

# Nastavení barvy výběru a fontů
THEME_SOLARIZED_DARK.selection_color = ACCENT_COLOR

# Nastavení fontů pro widgety a nadpisy
THEME_SOLARIZED_DARK.widget_font = FONT_NAME
THEME_SOLARIZED_DARK.title_font = FONT_NAME
