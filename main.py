import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    
    pygame.init()  #init pygame
    clock = pygame.time.Clock()  #new clock
    dt = 0 # delta time
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # set screen size
    updatable = pygame.sprite.Group()  # create updatable group
    drawable = pygame.sprite.Group()   # create drawable group
    asteroids = pygame.sprite.Group()  #create a asteroid group
    shots = pygame.sprite.Group() # create shots group
    Player.containers = (updatable, drawable) # add player to updatable and drawable groups
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable  # add asteroidfield to updatable container
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)  # move player to below player.containers
    asteroid_field = AsteroidField()
    while True:    # endless loop to run game
        log_state()   # log game statis

        for event in pygame.event.get():    
            if event.type == pygame.QUIT:   # close button working on game window
                return
        
        updatable.update(dt)       # move player before refresh    
        for asteroid in asteroids:#check player position against all asteroids in group for collision in circleshape
            if asteroid.collides_with(player):
                log_event("player_hit")
                print ("Game over!")  
                sys.exit()  
            for shot in shots:
                 if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        screen.fill("black")    # fills game window with black variable    
        
        for sprite in drawable:  # loops through and draws everything in drawable group
            sprite.draw(screen)
        
        pygame.display.flip()  # refreshes screen called last
        
        dt = clock.tick(60) / 1000  #limit clock to 60FPS


if __name__ == "__main__":
    main()
