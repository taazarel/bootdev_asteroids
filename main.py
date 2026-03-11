import pygame
import constants as c
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {c.SCREEN_WIDTH}\nScreen height: {c.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 0
            pass
        screen.fill("black")
        pygame.display.flip()


if __name__ == "__main__":
    main()
