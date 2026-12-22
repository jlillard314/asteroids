import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import (
    LINE_WIDTH,
    ASTEROID_MIN_RADIUS
)


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)


    #split function to break apart shot asteroids
    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return None
        log_event("asteroid_split")
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        #calculate positive rotation
        pos_angle = random.uniform(20,50)
        pos_velocity = self.velocity.rotate(pos_angle)
        pos_asteroid = Asteroid(self.position.x,self.position.y,new_radius)
        pos_asteroid.velocity = pos_velocity * 1.2

        #calculate negative rotation
        neg_angle = pos_angle * -1
        neg_velocity = self.velocity.rotate(neg_angle)
        neg_asteroid = Asteroid(self.position.x,self.position.y,new_radius)
        neg_asteroid.velocity = neg_velocity * 1.2
    #end split
