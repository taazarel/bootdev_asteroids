from player import Player
import pygame
import constants as c
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {c.SCREEN_WIDTH}\nScreen height: {c.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT))
    dt = 0
    clock = pygame.time.Clock()
    p1 = Player(c.SCREEN_WIDTH // 2, c.SCREEN_HEIGHT // 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 0
            pass
        p1.update(dt)
        screen.fill("black")
        p1.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
