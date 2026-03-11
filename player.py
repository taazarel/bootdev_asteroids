from shot import Shot
import circleshape
import constants as c
import pygame


class Player(circleshape.CircleShape):
    def __init__(
        self,
        x,
        y,
    ):
        super().__init__(x, y, c.PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        points = self.triangle()
        return pygame.draw.polygon(screen, "white", points, c.LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += c.PLAYER_TURN_SPEED * dt

    def move(self, dt):
        movement_vector = (
            pygame.Vector2(0, 1).rotate(self.rotation) * c.PLAYER_SPEED * dt
        )
        self.position += movement_vector

    def shoot(self, dt):
        x, y = self.position
        if self.cooldown > 0:
            pass
        else:
            self.cooldown = c.PLAYER_SHOT_COOLDOWN_SECONDS
            Shot(x, y).velocity = (
                pygame.Vector2(0, 1).rotate(self.rotation) * c.PLAYER_SHOT_SPEED
            )

    def update(self, dt):
        self.cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot(dt)
