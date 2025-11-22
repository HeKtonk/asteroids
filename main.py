import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player 

def main():
    pygame.init()
    print("Starting Asteroids with pygame version: %s" % pygame.version.ver)
    print("Screen width: 1280")
    print("Screen height: 720")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0

    while True:
        # the logger
        log_state()

        # Exiting the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # fill the screen
        screen.fill("black")
        
        # instantiate the player
        player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        player.update(dt)
        player.draw(screen)

        # restrict refresh rate at 60fps
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
