import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player 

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
    
    # adding Player's class in both group
    Player.containers = (updatable, drawable)

    # instanciate a player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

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
        for thing in drawable:
            thing.draw(screen)

        # restrict refresh rate at 60fps
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
