import random
import pygame
from circleshape import CircleShape
import constants
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius,
                            width=constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS: return
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(split_angle) * 1.2
        v2 = self.velocity.rotate(-split_angle) * 1.2
        radius = self.radius - constants.ASTEROID_MIN_RADIUS
        Asteroid(*self.position, radius).velocity = v1
        Asteroid(*self.position, radius).velocity = v2
