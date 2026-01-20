import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player
 
def main():
    
    pygame.init()  #init pygame
    clock = pygame.time.Clock()  #new clock
    dt = 0 # delta time
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # set screen size
    updatable = pygame.sprite.Group()  # create updatable group
    drawable = pygame.sprite.Group()   # create drawable group
    Player.containers = (updatable, drawable) # add player to updatable and drawable groups
    player = Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)  # move player to below player.containers

    while True:    # endless loop to run game
        log_state()   # log game statis

        for event in pygame.event.get():    
            if event.type == pygame.QUIT:   # close button working on game window
                return
        
        updatable.update(dt)       # move player before refresh    
            
        screen.fill("black")    # fills game window with black variable    
        player.draw(screen)
        pygame.display.flip()  # refreshes screen called last
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
