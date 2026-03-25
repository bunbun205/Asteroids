import random

import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        first_asteroid_dir = self.velocity.rotate(angle)
        second_asteroid_dir = self.velocity.rotate(-angle)
        newRadius = self.radius - ASTEROID_MIN_RADIUS
        firstAsteroid = Asteroid(self.position[0], self.position[1], newRadius)
        second_asteroid = Asteroid(self.position[0], self.position[1], newRadius)
        firstAsteroid.velocity = first_asteroid_dir * 1.2
        second_asteroid.velocity = second_asteroid_dir * 1.2
