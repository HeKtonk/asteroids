import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player 
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    
    print("Starting Asteroids with pygame version: %s" % pygame.version.ver)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # clock creation
    clock = pygame.time.Clock()
    dt = 0

    # group creation
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroidfield = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # adding Player's class in both group
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawable, shots)

    # instanciate a player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # instanciate an asteroid field
    a_field = AsteroidField()

    while True:
        # the logger
        log_state()

        # Exit the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # fill the screen
        screen.fill("black")
        
        # group actions
        for thing in updatable:
            thing.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.kill()
        for thing in drawable:
            thing.draw(screen)

        # restrict refresh rate at 60fps
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
