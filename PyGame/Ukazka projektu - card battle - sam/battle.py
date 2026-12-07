import pygame
import settings as st



def draw_bar(screen, x, icon, value, max_value, color,
             width=200, height=14, y=28):
    """Nakreslí obecný ukazatel (text + lišta s ohraničením)."""
    percentage = value / max_value
    current_width = int(width * max(0, min(1, percentage)))

    # Text s aktuální hodnotou
    text_font = pygame.font.SysFont("Segoe UI Emoji", 18)
    text = text_font.render(f"{icon}: {value}/{max_value}", True, st.TEXT_COLOR)
    screen.blit(text, (x, 4))

    # Pozadí, aktuální hodnota, ohraničení
    pygame.draw.rect(screen, st.BACKGROUND_COLOR, (x, y, width, height))
    pygame.draw.rect(screen, color, (x, y, current_width, height))
    pygame.draw.rect(screen, st.TEXT_COLOR, (x, y, width, height), 3)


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
    draw_bar(screen, st.HEALTH_BAR_START_X, st.UNICODE_HEART, player.health, player.max_health, color)


def draw_player_mana_bar(screen, player):
    """Nakreslí ukazatel many hráče."""
    draw_bar(screen, st.MANA_BAR_START_X, st.UNICODE_MANA, player.mana, player.max_mana, st.ACCENT_COLOR)

def draw_player_block_bar(screen, player):
    """Nakreslí ukazatel bloků hráče."""
    draw_bar(screen, st.BLOCK_BAR_START_X, st.UNICODE_ARMOR, player.armor, player.max_armor, st.BLOCK_COLOR)

def draw_player_stats(screen,player):
    pygame.draw.rect(
                screen,
                st.PANEL_COLOR,
                (0, 0, st.SCREEN_WIDTH, st.BATTLE_HERO_STATS_PANEL_HEIGHT)
            )
    draw_player_health_bar(screen, player)
    draw_player_mana_bar(screen, player)
    draw_player_block_bar(screen,player)




def battle_loop(screen,**kwargs):
    """Hlavní smyčka bitvy."""
    player=kwargs.get('player')
    enemy = kwargs.get('enemy')

    forrest = pygame.image.load("assets/forrest.png")
    forrest = pygame.transform.scale(forrest, (screen.get_width(), screen.get_height()))
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        screen.blit(forrest, (0, 0))
        draw_player_stats(screen, player)
        player.update()
        enemy.update()
        screen.blit(enemy.image, enemy.rect)
        screen.blit(player.image, player.rect)


        pygame.display.flip()
        clock.tick(st.FPS)


if __name__ == "__main__":
   import main
