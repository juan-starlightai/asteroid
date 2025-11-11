import ast
import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

pygame.init()

clock = pygame.time.Clock()
dt = 0

x = SCREEN_WIDTH / 2
y = SCREEN_HEIGHT / 2

updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()

asteroids = pygame.sprite.Group()

shots = pygame.sprite.Group()



Player.containers = (updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
AsteroidField.containers = (updatable)
Shot.containers = (shots, updatable, drawable)

player = Player(x, y, PLAYER_RADIUS)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

asteroid_field = AsteroidField()



running = True
while running:
    log_state()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill("black")
    for sprite in drawable:
        sprite.draw(screen)
    updatable.update(dt)

    for asteroid in asteroids:
        is_colliding = player.collides_with(asteroid)


        if is_colliding == True:
            log_event("player_hit")
            print("Game over!")
            sys.exit()
    
        for shot in shots:
            is_colliding_shot = shot.collides_with(asteroid)

            if is_colliding_shot == True:
                log_event("asteroid_shot")
                shot.kill()
                asteroid.split()

    pygame.display.flip()

    

    dt = clock.tick(60) / 1000



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
