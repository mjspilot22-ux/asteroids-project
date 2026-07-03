from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        Asteroid.kill(self)
        if Asteroid.radius <= ASTEROID_MIN_RADIUS:
            return
        else (
            log_event("asteroid_split"),
            random.uniform(-50, 20),
            Asteroid.velocity.rotate(random.uniform(-50, 20)),
                Asteroid.velocity.rotate(random.uniform(50, -20)),
                new_radius = old_radius - ASTEROID_MIN_RADIUS,
                Asteroid_1 = Asteroid(Asteroid.position.x, Asteroid.position.y, new_radius),
                Asteroid_2 = Asteroid(Asteroid.position.x, Asteroid.position.y, new_radius),
                Asteroid_1.velocity = Asteroid.velocity * 1.2,
                Asteroid_2.velocity = Asteroid.velocity * 1.2
        ):