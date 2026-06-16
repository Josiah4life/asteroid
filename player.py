from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot
from constants import PLAYER_SHOOT_SPEED
import pygame

class Player(CircleShape):
    def __init__(self, x: int, y: int):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0.0
    
    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        # The origin (0, 0) sits exactly in the top-left corner of our monitor screen.
        forward = pygame.Vector2(0, -1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen: pygame.Surface) -> None:
        points = self.triangle()
        pygame.draw.polygon(screen, "white", points, LINE_WIDTH)
        
    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt
        
    def update(self, dt: float) -> None:
        
        self.timer = max(0.0, self.timer - dt)
        # Check which keyboard keys are currently being pressed down
        keys = pygame.key.get_pressed()

        # If 'A' is held down, rotate left by passing a negative dt
        if keys[pygame.K_a]:
            self.rotate(-dt)
            
        # If 'D' is held down, rotate right normally
        if keys[pygame.K_d]:
            self.rotate(dt)
            
        # If 'W' is held down, rotate left by passing a negative dt
        if keys[pygame.K_w]:
            self.move(dt)
            
        # If 'S' is held down, rotate right normally
        if keys[pygame.K_s]:
            self.move(-dt)
            
        if keys[pygame.K_SPACE]:
            self.shoot()
            
    def move(self, dt: float):
        unit_vector = pygame.Vector2(0, -1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        
    def shoot(self) -> None:
        
        if self.timer > 0:
            return
        
        self.timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        # 1. Spawn a bullet at the player's exact center coordinates
        new_shot = Shot(self.position.x, self.position.y)
        
        # 2. Start with a baseline vector pointing straight up (0, -1)
        # Note: In Pygame's grid, pointing up is a negative Y value!
        direction = pygame.Vector2(0, -1)
        
        # 3. Rotate that vector arrow to match the ship's current rotation angle
        direction = direction.rotate(self.rotation)
        
        # 4. Scale it up by our speed constant and assign it to the bullet's velocity
        new_shot.velocity = direction * PLAYER_SHOOT_SPEED