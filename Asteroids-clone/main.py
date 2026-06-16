import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
import sys
from shot import Shot
import random
import pygame
from asteroid import Particle

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Particle.containers = (updatable, drawable)
    asteroid_field = AsteroidField()
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    current_score = 0
    
    while True:
        log_state()
        dt = clock.tick(60) / 1000
        updatable.update(dt)

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    current_score += 1
                    for _ in range(20):
                        velocity = pygame.Vector2(0, 1)
                        velocity = velocity.rotate(random.uniform(0, 360))
                        velocity *= random.uniform(50, 150)
                        particle = Particle(
                            asteroid.position.x, asteroid.position.y, velocity
                        )

                    asteroid.split()
                    shot.kill()

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                print(f"Final Score: {current_score}")
                sys.exit()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print(f"Final Score: {current_score}")
                return

        screen.fill("black")

        for sprite in drawable:
            sprite.draw(screen)

        font = pygame.font.Font(None, 36)    
        score_surface = font.render(f"Score: {current_score}", True, (255, 255, 255))
        screen.blit(score_surface, (10, 10))
        pygame.display.flip()




    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
if __name__ == "__main__":
    main()
