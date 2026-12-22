import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    # Group Setup
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Container Setup
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Initialization
    my_field = AsteroidField()
    P1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) #P1 is player 1

    #below this starts the "game loop"
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
               return
        screen.fill("black")
        updatable.update(dt)

        #check for shot/asteroid collisions:
        for each_asteroid in asteroids:
            for each_shot in shots:
                if (each_shot.collides_with(each_asteroid)):
                    log_event("asteroid_shot")
                    #call kill() for both items to remove them from game.
                    each_shot.kill()
                    each_asteroid.split()
        #end  shot/asteroid collision check.

        #check for player collision
        for each_asteroid in asteroids:
            if (P1.collides_with(each_asteroid)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        #end player collision check.

        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000 #delta time.
    #end "game loop"

if __name__ == "__main__":
    main()
