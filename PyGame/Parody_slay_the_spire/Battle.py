import pygame
import settings as st

class Battle:
    def __init__(self, screen, background_image_path):
        self.screen = screen
        self.running = True
        self.round = 1
        self.background =pygame.image.load(background_image_path)
        self.background = pygame.transform.scale(self.background, (st.SCREEN_WIDTH, st.SCREEN_HEIGHT))


    def run(self, **kwargs):
        self.running = True

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == pygame.MOUSEBUTTONDOWN:
                        # Handle next action
                        pass
                elif event.type == pygame.MOUSEMOTION:
                    mouse_pos = event.pos

            self.screen.fill(self.background, (0, 0))
            # Draw battle elements here

            pygame.display.flip()
            self.clock.tick(st.FPS)
