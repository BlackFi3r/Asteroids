from constants import PLAYER_RADIUS
from circleshape import CircleShape
import pygame
from constants import PLAYER_TURN_SPEED
from constants import PLAYER_SPEED
from shot import Shot
from constants import PLAYER_SHOT_SPEED
from constants import PLAYER_SHOOT_COOLDOWN

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x ,y, PLAYER_RADIUS)
        self.rotation = 0
        self.velocity = pygame.Vector2(0, 0)
        self.shot_cooldown = 0
    
        

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shot_cooldown -= dt
        super().update(dt)

        if keys[pygame.K_SPACE]:
            self.shoot()
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)   

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shot_cooldown > 0:
            return
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        shot_velocity = rotated_vector * PLAYER_SHOT_SPEED
        shot_position = self.position + rotated_vector * self.radius
        shot = Shot(shot_position.x, shot_position.y)
        shot.velocity = shot_velocity

    def collides_with(self, other):
        # Get the actual world positions for both shapes
        player_nodes = self.triangle()
        asteroid_nodes = other.get_polygon()

        # 1. Check if any player vertex is inside the asteroid
        # We do this by checking if a player point is close to any asteroid edge
        if self._check_polygon_collision(player_nodes, asteroid_nodes):
            return True
    
        # 2. Check if any asteroid vertex is inside the player
        if self._check_polygon_collision(asteroid_nodes, player_nodes):
            return True

        return False

    def _check_polygon_collision(self, poly1, poly2):
        # Helper to check if vertices of poly1 are colliding with edges of poly2
        for p in poly1:
            for i in range(len(poly2)):
                A = poly2[i]
                B = poly2[(i + 1) % len(poly2)]
            
                # Use your "closest point on edge" logic here
                edge = B - A
                vec_to_point = p - A
                if edge.length_squared() != 0:
                    t = max(0, min(1, vec_to_point.dot(edge) / edge.length_squared()))
                    closest_point = A + t * edge
                
                    # If the point is essentially on the edge (or very close)
                    if p.distance_to(closest_point) < 1: # 1 pixel tolerance
                        return True
        return False



        
        
        