import pygame
from constants import *
from circleshape import *
from shot import *

class Player(CircleShape):

    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen,"black",self.triangle())
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
        pass

        # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate (self,dt):
        self.rotation+=PLAYER_TURN_SPEED*dt

    def update (self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.cooldown-=dt

        if keys[pygame.K_a]:
            self.rotate(dt*-1) 
        if keys[pygame.K_d]:
            self.rotate(dt)  
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt*-1)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move (self,dt):
        unit_vector=pygame.Vector2(0,1)
        rotated_vector=unit_vector.rotate(self.rotation)
        rotated_vector_speed=rotated_vector*PLAYER_SPEED*dt
        self.position+=rotated_vector_speed

    def shoot(self):
        if self.cooldown > 0:
            pass
        else:
            self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
            pewpew=Shot(self.position.x, self.position.y)
            pewpew.velocity=pygame.Vector2(0,1).rotate(self.rotation)*PLAYER_SHOOT_SPEED
