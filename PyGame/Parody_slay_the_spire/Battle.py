import pygame
import settings as st

class Battle:
    def __init__(self, screen, background_image_path, player, enemy):
        self.screen = screen
        self.running = True
        self.round = 1
        self.background_image =pygame.image.load(background_image_path)
        self.background_image = pygame.transform.scale(self.background_image, (st.SCREEN_WIDTH, st.SCREEN_HEIGHT+3))
        self.clock = pygame.time.Clock()
        self.player = player
        self.enemy = enemy
    def get_bar_dimensions(self):
        """Vrací dynamické rozměry pro grafy - width, height, y pozici."""
        # Šířka lišty se přizpůsobí rozlišení
        bar_width = st.get_scaled_value(200)  # Originální 200 pixelů na 1280x720
        bar_height = st.get_scaled_value(14)   # Originální 14 pixelů
        bar_y = st.get_scaled_value(28)        # Originální Y offset
        font_size = max(14, int(st.get_scaled_value(18)))  # Minimum 14, jinak scalované

        return int(bar_width), int(bar_height), int(bar_y), font_size

    def draw_bar(self, x, icon, value, max_value, color):
        """Nakreslí obecný ukazatel (text + lišta s ohraničením)."""
        bar_width, bar_height, bar_y, font_size = self.get_bar_dimensions()

        percentage = value / max_value
        current_width = int(bar_width * max(0, min(1, percentage)))

        # Text s aktuální hodnotou
        text_font = pygame.font.SysFont("Segoe UI Emoji", font_size)
        text = text_font.render(f"{icon}: {value}/{max_value}", True, st.TEXT_COLOR)
        self.screen.blit(text, (x, 4))

        # Pozadí, aktuální hodnota, ohraničení
        pygame.draw.rect(self.screen, st.BACKGROUND_COLOR, (x, bar_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, color, (x, bar_y, current_width, bar_height))
        pygame.draw.rect(self.screen, st.TEXT_COLOR, (x, bar_y, bar_width, bar_height), 3)


    def get_health_color(self, percentage):
        """Vrátí barvu podle procenta zdraví."""
        if percentage > 0.8:
            return st.PLAYER_HEALTH_80_COLOR
        if percentage > 0.5:
            return st.PLAYER_HEALTH_50_COLOR
        return st.PLAYER_HEALTH_20_COLOR


    def draw_player_health_bar(self):
        """Nakreslí ukazatel zdraví hráče."""
        color = self.get_health_color(self.player.health / self.player.max_health)
        self.draw_bar(st.get_health_bar_x(), st.UNICODE_HEART, self.player.health, self.player.max_health, color)



    def draw_player_mana_bar(self):
        """Nakreslí ukazatel many hráče."""
        self.draw_bar(st.get_mana_bar_x(), st.UNICODE_MANA, self.player.mana, self.player.max_mana, st.ACCENT_COLOR)

    def draw_player_block_bar(self):
        """Nakreslí ukazatel bloků hráče."""
        self.draw_bar(st.get_block_bar_x(), st.UNICODE_ARMOR, self.player.armor, self.player.max_armor, st.BLOCK_COLOR)

    def draw_player_stats(self):
        pygame.draw.rect(
                    self.screen,
                    st.PANEL_COLOR,
                    (0, 0, st.SCREEN_WIDTH, st.get_stats_panel_height())
                )
        self.draw_player_health_bar()
        self.draw_player_mana_bar()
        self.draw_player_block_bar()

    def draw_characters(self):
        """Nakreslí hráče a nepřítele na obrazovku."""
        self.screen.blit(self.player.image, self.player.rect)
        self.screen.blit(self.enemy.image, self.enemy.rect)
    def draw(self):
        self.screen.blit(self.background_image, (0, 0))
        self.draw_player_stats()
        self.draw_characters()
        self.draw_cards(pygame.mouse.get_pos())
        # Draw other battle elements here

    def update(self):
        """Aktualizuje stav bitvy."""
        # Aktualizace animací, karet, efektů atd.
        self.player.update()
        self.enemy.update()
       def draw_cards(self, mouse_pos):
        """Nakreslí karty hráče."""

        card_to_play = None  # Inicializace proměnné pro vybranou kartu
        card_x_offset, card_y_offset = mouse_pos if mouse_pos else (0, 0)
        card_y = st.get_card_position_y()
        card_start_x = st.get_card_start_x()
        card_spacing = st.get_card_spacing()

        for i, card in enumerate(self.player.hand):
            card_x = card_start_x + i * (card.image.get_width() + card_spacing)
            card.rect.topleft = (card_x, card_y)

            if mouse_pos and (card.rect.collidepoint(mouse_pos) or card.rect.collidepoint((card_x_offset, card_y_offset +card.image.get_height() * 0.6))):  # Kontrola, zda je myš nad kartou
                card.rect.topleft = (card_x, card_y-card.image.get_height() * 0.6)  # Posun karty nahoru při najetí myší
                self.screen.blit(card.image, card.rect)
                pygame.draw.rect(self.screen, st.CARD_HIGHLIGHT_COLOR, card.rect, st.CARD_HIGHLIGHT_BORDER_WIDTH)
                card_to_play = card  # Označí kartu jako vybranou k hraní
            else:
                self.screen.blit(card.image, card.rect)
        return card_to_play   # Vrátí vybranou kartu
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == pygame.MOUSEBUTTONDOWN:
                    # Handle next action
                    self.player.play_card(self.draw_cards(pygame.mouse.get_pos()), self.enemy)  # Hráč zahraje kartu, pokud je vybrána
            elif event.type == pygame.MOUSEMOTION:
                mouse_pos = event.pos
                # Handle mouse motion if needed



    def start_battle(self):
        self.running = True

        while self.running:
            self.handle_events()
            self.draw()
            self.update()
            # Draw battle elements here

            pygame.display.flip()
            self.clock.tick(st.FPS)


if __name__ == "__main__":
    import main
