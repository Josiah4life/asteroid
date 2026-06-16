import pygame
from circleshape import CircleShape
from circleshape import CircleShape
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        # Pass the positions and size right up to the CircleShape template
        super().__init__(x, y, radius)
        
    def draw(self, screen: pygame.Surface) -> None:
        # Tell pygame to draw a hollow white circle at this object's exact position map coordinates
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        
    def split(self) -> None:
        #IMMEDIATELY KILL THIS ASTEROID ===
        self.kill()
        
        #CHECK IF IT IS A SMALL ROCK ===
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        # Roll a random angle deviation between 20 and 50 degrees
        random_angle = random.uniform(20, 50)
        
        vector_a = self.velocity.rotate(random_angle)
        vector_b = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        asteroid_one = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_two = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_one.velocity = vector_a * 1.2
        asteroid_two.velocity = vector_b * 1.2