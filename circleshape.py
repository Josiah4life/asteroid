import pygame

# Base class for game objects (Asteroids, Player ship, etc.) that use circle boundaries
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # Automatically hooks this object into Pygame's sprite management system
        # Attr is simply any variable or method that belongs to an object or a class
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        
        # Current position coordinates (X, Y) on the screen map graph
        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        
        # Current speed and direction (starts perfectly still at 0, 0)
        self.velocity = pygame.Vector2(0, 0)
        
        # How far out the boundary stretches from the center (for physics/hitboxes)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # Subclasses (like Player) will override this to paint their shapes on screen
        pass

    def update(self, dt: float) -> None:
        # Subclasses will override this to move the object using delta time (dt)
        pass
    
    def collides_with(self, other: "CircleShape") -> bool:
        # Calculate the actual distance between the two center points
        distance = self.position.distance_to(other.position)
        # Check if that distance is close enough to touch boundaries
        return distance <= (self.radius + other.radius)
        