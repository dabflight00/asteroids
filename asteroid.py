import random
import pygame
from circleshape import CircleShape
from logger import log_event
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            new_vec = self.velocity.rotate(angle)
            newsec_vec = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_new = Asteroid(self.position[0], self.position[1], new_radius)
            second_new = Asteroid(self.position[0], self.position[1], new_radius)
            first_new.velocity = (new_vec*1.2)
            second_new.velocity = (newsec_vec*1.2)

