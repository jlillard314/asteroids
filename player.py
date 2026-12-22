import pygame
from circleshape import CircleShape
from shot import Shot
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS
)


#create new class that inherits from CircleShape
class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen) -> None:
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)

    def rotate(self, dt) -> None:
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt
        if keys[pygame.K_a]:
            self.rotate(dt * -1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return None
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            my_shot = Shot(self.position.x, self.position.y)
            shot_vector = pygame.Vector2(0,1)
            rotated_shot_vector = shot_vector.rotate(self.rotation)
            my_shot.velocity = rotated_shot_vector * PLAYER_SHOOT_SPEED


    def move(self, dt) -> None:
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

