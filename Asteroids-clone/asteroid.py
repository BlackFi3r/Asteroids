from constants import LINE_WIDTH
from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        # Inside Asteroid.__init__
        self.points = []
        segments = 8 # More segments = smoother, fewer = more jagged
        for i in range(segments):
            angle = (i / segments) * 360
            # Randomize the distance between 70% and 100% of the radius
            random_radius = self.radius * random.uniform(0.7, 1.0)
            point = pygame.Vector2(0, random_radius).rotate(angle)
            self.points.append(point)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vector_a = self.velocity.rotate(angle)
        vector_b = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_a.velocity = vector_a * 1.2
        asteroid_b.velocity = vector_b * 1.2

    def draw(self, screen):
        # Draw the asteroid as a polygon using its points
        actual_points = [self.position + p for p in self.points]
        pygame.draw.polygon(screen, "white", actual_points, LINE_WIDTH)



    def update(self, dt: float) -> None:
        # Update the asteroid's position based on its velocity
        self.position += self.velocity * dt
        super().update(dt)

    def get_polygon(self):
        # Return the actual points of the asteroid for collision detection
        return [self.position + p for p in self.points]



class Particle(CircleShape):
    def __init__(self, x: float, y: float, velocity: pygame.Vector2) -> None:
        super().__init__(x, y, 2)
        self.velocity = velocity
        self.lifetime = 1.0
        

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.lifetime -= dt
        self.velocity *= 0.99
        if self.lifetime <= 0:
            self.kill()
        super().update(dt)

    
    
