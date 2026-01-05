# Pausing this project until I can overcome:
# import problem: Cannot import code from
# files in same directory as the main.py file.

import pygame as pg
import pygame.locals as pgl
from logger import log_state, log_event
import constants
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
from circleshape import *

 
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE = 0.8  # seconds
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS

PLAYER_TURN_SPEED = 300
PLAYER_RADIUS = 20


def main():
    print(f'Starting Asteroids')
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    pg.init()
    myClock = pg.time.Clock() 
    screen = pg.display.set_mode(size=(SCREEN_WIDTH, SCREEN_HEIGHT)) 
    updatable = pg.sprite.Group()
    drawable = pg.sprite.Group()
    asteroids = pg.sprite.Group()
    shots = pg.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()
    pg.display.set_caption('Kens Asteroids')

    while True:
        log_state()
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
                
    
        screen.fill('black')
        elapsedTime = myClock.tick(60)
        dt = elapsedTime/1000 
        updatable.update(dt)
        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event('asteroid_shot')
                    a.split()
                    s.kill()
        for a in asteroids:
            if a.collides_with(player):
                log_event('player_hit')
                print("Game over!")
                exit()
        for d in drawable:
            d.draw(screen)
        pg.display.flip()

if __name__=='__main__':
    main()

