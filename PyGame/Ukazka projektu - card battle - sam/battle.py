import pygame
import settings as st

def battle_loop(screen,**kwargs):
    """Hlavní smyčka bitvy."""
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        

        pygame.display.flip()
        clock.tick(st.FPS)