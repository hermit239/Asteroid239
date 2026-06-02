import pygame
from circleshape import *
from constants import *

class Shot(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,SHOT_RADIUS,LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        if (
            self.position.x < 0
            or self.position.x > SCREEN_WIDTH
            or self.position.y < 0
            or self.position.y > SCREEN_HEIGHT):
            self.kill()
