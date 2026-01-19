import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player
 
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f" Screen width:",SCREEN_WIDTH)
    print(f"Screen height:",SCREEN_HEIGHT)
    pygame.init()  #init pygame
    clock = pygame.time.Clock()  #new clock
    dt = 0 # delta time
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # set screen size
    black = (0,0,0)  # tuple for screen.fill, color black
    player1 = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2, radius = PLAYER_RADIUS)
    

    while True:    # endless loop to run game
        log_state()   # log game statis
        for event in pygame.event.get():    
            if event.type == pygame.QUIT:   # close button working on game window
                return
            
        screen.fill(black)    # fills game window with black variable    
        player1.draw(screen)
        pygame.display.flip()  # refreshes screen called last
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
