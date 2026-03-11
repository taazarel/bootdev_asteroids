import pygame
import circleshape
import constants as c


class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        return pygame.draw.circle(
            screen, "white", self.position, self.radius, c.LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt
