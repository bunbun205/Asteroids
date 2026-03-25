import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    message = f"Starting Asteroids with pygame version: {pygame.version.ver}"
    width = f"Screen width: {SCREEN_WIDTH}"
    height = f"Screen height: {SCREEN_HEIGHT}"
    print(message)
    print(width)
    print(height)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        screen.fill("black")
        pygame.display.flip()

if __name__ == "__main__":
    main()
