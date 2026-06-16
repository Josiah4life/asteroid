import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        # Pass the starting coordinates and our custom bullet size up to CircleShape
        super().__init__(x, y, SHOT_RADIUS)
        
    def draw(self, screen: pygame.Surface) -> None:
        # Draw the bullet as a small white hollow circle
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        # Move the bullet forward in a straight line based on its velocity vector
        self.position += self.velocity * dt