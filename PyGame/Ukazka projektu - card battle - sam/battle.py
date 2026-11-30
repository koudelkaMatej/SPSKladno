import pygame
import settings as st

forrest = pygame.image.load("assets/forrest.png")
forrest = pygame.transform.scale(forrest, (st.SCREEN_WIDTH, st.SCREEN_HEIGHT))

def battle_loop(screen,**kwargs):
    """Hlavní smyčka bitvy."""
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
        screen.blit(forrest, (0, 0))

        

        pygame.display.flip()
        clock.tick(st.FPS)