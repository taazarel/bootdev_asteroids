import random
from logger import log_event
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

    def split(self):
        self.kill()
        if self.radius <= c.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        x, y = self.position
        new_radius = self.radius - c.ASTEROID_MIN_RADIUS
        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)
        Asteroid(x, y, new_radius).velocity = v1 * 1.2
        Asteroid(x, y, new_radius).velocity = v2 * 1.2

    def update(self, dt):
        self.position += self.velocity * dt
