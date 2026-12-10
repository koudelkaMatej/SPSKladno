import pygame
import pygame_menu
from enum import Enum
REFERENCE_SCREEN_WIDTH = 1280
REFERENCE_SCREEN_HEIGHT = 720

scale_factor = (1.0, 1.0)  # Výchozí měřítko (1.0 znamená žádné měřítko)

SCREEN_WIDTH = REFERENCE_SCREEN_WIDTH
SCREEN_HEIGHT = REFERENCE_SCREEN_HEIGHT

# ==================================================
# VÝBĚR EFEKTŮ
# ==================================================

class EffectType(Enum):
    """Typy efektů, které mohou být aplikovány na hráče nebo karty."""
    STUN = "stun"
    SILENCE = "ticho"
    NEGATE_DEBUFF = "negace debufu"
    POISON = "jed"
    SLOW = "pomalý"
    FREEZE = "zmrazení"
    HEAL = "léčení"
    ATTACK = "utok"
    SUPPORT = "podpora"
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
PLAYER_BASE_CARD_PATH = "cards/base/"  # Base path for card images
PLAYER_STARTING_GOLD = 10  # Starting gold for the player
PLAYER_IMAGES_PATH = "assets/hero/"
PLAYER_SCALE_REFERENCE = 1  # Scale na referenčním rozlišení
PLAYER_ANIMATION_SPEED = 140  # milliseconds per frame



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
UNICODE_POISON = "\u2620"  # ☠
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
# UNICODE BARVY
# ==================================================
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


def on_change_scale_factor():
    """Vypočítá měřítko na základě referenční hodnoty a aktuálního rozměru obrazovky."""
    global scale_factor
    scale_factor = (SCREEN_WIDTH / REFERENCE_SCREEN_WIDTH, SCREEN_HEIGHT / REFERENCE_SCREEN_HEIGHT)


