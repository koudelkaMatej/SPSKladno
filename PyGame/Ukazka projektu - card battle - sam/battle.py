import pygame
import settings as st



def get_bar_dimensions():
    """Vrací dynamické rozměry pro grafy - width, height, y pozici."""
    # Šířka lišty se přizpůsobí rozlišení
    bar_width = st.get_scaled_value(200)  # Originální 200 pixelů na 1280x720
    bar_height = st.get_scaled_value(14)   # Originální 14 pixelů
    bar_y = st.get_scaled_value(28)        # Originální Y offset
    font_size = max(14, int(st.get_scaled_value(18)))  # Minimum 14, jinak scalované
    
    return int(bar_width), int(bar_height), int(bar_y), font_size


def draw_bar(screen, x, icon, value, max_value, color):
    """Nakreslí obecný ukazatel (text + lišta s ohraničením)."""
    bar_width, bar_height, bar_y, font_size = get_bar_dimensions()
    
    percentage = value / max_value
    current_width = int(bar_width * max(0, min(1, percentage)))

    # Text s aktuální hodnotou
    text_font = pygame.font.SysFont("Segoe UI Emoji", font_size)
    text = text_font.render(f"{icon}: {value}/{max_value}", True, st.TEXT_COLOR)
    screen.blit(text, (x, 4))

    # Pozadí, aktuální hodnota, ohraničení
    pygame.draw.rect(screen, st.BACKGROUND_COLOR, (x, bar_y, bar_width, bar_height))
    pygame.draw.rect(screen, color, (x, bar_y, current_width, bar_height))
    pygame.draw.rect(screen, st.TEXT_COLOR, (x, bar_y, bar_width, bar_height), 3)


def get_health_color(percentage):
    """Vrátí barvu podle procenta zdraví."""
    if percentage > 0.8:
        return st.PLAYER_HEALTH_80_COLOR
    if percentage > 0.5:
        return st.PLAYER_HEALTH_50_COLOR
    return st.PLAYER_HEALTH_20_COLOR


def draw_player_health_bar(screen, player):
    """Nakreslí ukazatel zdraví hráče."""
    color = get_health_color(player.health / player.max_health)
    draw_bar(screen, st.get_health_bar_x(), st.UNICODE_HEART, player.health, player.max_health, color)


def draw_player_mana_bar(screen, player):
    """Nakreslí ukazatel many hráče."""
    draw_bar(screen, st.get_mana_bar_x(), st.UNICODE_MANA, player.mana, player.max_mana, st.ACCENT_COLOR)

def draw_player_block_bar(screen, player):
    """Nakreslí ukazatel bloků hráče."""
    draw_bar(screen, st.get_block_bar_x(), st.UNICODE_ARMOR, player.armor, player.max_armor, st.BLOCK_COLOR)

def draw_player_stats(screen,player):
    pygame.draw.rect(
                screen,
                st.PANEL_COLOR,
                (0, 0, st.SCREEN_WIDTH, st.get_stats_panel_height())
            )
    draw_player_health_bar(screen, player)
    draw_player_mana_bar(screen, player)
    draw_player_block_bar(screen,player)



def draw_cards(screen, player, mouse_pos=None):
    """Nakreslí karty hráče."""

    card_to_play = None  # Inicializace proměnné pro vybranou kartu
    card_x_offset, card_y_offset = mouse_pos if mouse_pos else (0, 0)
    card_y = st.get_card_position_y()
    card_start_x = st.get_card_start_x()
    card_spacing = st.get_card_spacing()
    
    for i, card in enumerate(player.hand):
        card_x = card_start_x + i * (card.image.get_width() + card_spacing)
        card.rect.topleft = (card_x, card_y)

        if mouse_pos and (card.rect.collidepoint(mouse_pos) or card.rect.collidepoint((card_x_offset, card_y_offset +card.image.get_height() * 0.6))):  # Kontrola, zda je myš nad kartou
            card.rect.topleft = (card_x, card_y-card.image.get_height() * 0.6)  # Posun karty nahoru při najetí myší
            screen.blit(card.image, card.rect)
            pygame.draw.rect(screen, st.CARD_HIGHLIGHT_COLOR, card.rect, st.CARD_HIGHLIGHT_BORDER_WIDTH)
            card_to_play = card  # Označí kartu jako vybranou k hraní
        else:
            screen.blit(card.image, card.rect)
    return card_to_play   # Vrátí vybranou kartu

def battle_reset(player):
    """Resetuje stav hráče na začátku bitvy."""
    player.reset_hand()

def draw_not_enough_mana_warning(screen, card_to_play):
    """Zobrazí varování, že hráč nemá dostatek many pro zahrání karty."""
    pygame.draw.rect(screen, (255, 0, 0), card_to_play.rect, 3)  # Zvýraznění červenou barvou, pokud není dostatek many
    # stejna tabulka jako v scenarios.py, ale pro bitvu
    msg_rect = pygame.Rect(
        st.SCREEN_WIDTH * 0.2, st.SCREEN_HEIGHT * 0.4,
        st.SCREEN_WIDTH * 0.6, st.SCREEN_HEIGHT * 0.15)
    pygame.draw.rect(screen, st.PANEL_COLOR, msg_rect,
                        border_radius=st.PANEL_RADIUS)
    pygame.draw.rect(screen, st.ACCENT_COLOR, msg_rect,
                        width=st.PANEL_BORDER_WIDTH,
                        border_radius=st.PANEL_RADIUS)
    font = pygame.font.SysFont("Segoe UI Emoji", 28)
    text = font.render("Nedostatek many!", True, st.TITLE_COLOR)
    screen.blit(text, text.get_rect(center=msg_rect.center))
    pygame.display.flip()
    pygame.time.delay(1000)  # Zpoždění 1 sekundy


def player_move(screen, player, enemy, card_to_play):
    """Zpracuje tah hráče."""
    if card_to_play is not None:
        if player.mana >= card_to_play.mana_cost:
            player.mana -= card_to_play.mana_cost
            player.play_card(card_to_play, enemy)
        else:
            draw_not_enough_mana_warning(screen, card_to_play)
def battle_loop(screen,**kwargs):
    """Hlavní smyčka bitvy."""
    player=kwargs.get('player')
    enemy = kwargs.get('enemy')
    mouse_pos = None
    forrest = pygame.image.load("assets/forrest.png")
    forrest = pygame.transform.scale(forrest, (screen.get_width(), screen.get_height()))
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            elif event.type == pygame.MOUSEMOTION:
                mouse_pos = event.pos
            if event.type == pygame.MOUSEBUTTONDOWN:
                card_to_play = draw_cards(screen, player, mouse_pos)
                player_move(screen, player, enemy, card_to_play)


        screen.blit(forrest, (0, 0))
        draw_player_stats(screen, player)
        player.update()
        enemy.update()
        screen.blit(enemy.image, enemy.rect)
        screen.blit(player.image, player.rect)
        card_to_play = draw_cards(screen, player, mouse_pos)
        pygame.display.flip()
        clock.tick(st.FPS)


if __name__ == "__main__":
   import main
