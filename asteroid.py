import pygame
import random
from constants import *
from circleshape import *
from asteroidfield import *
from logger import *

class Asteroid(CircleShape):
    
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "black", self.position, self.radius)
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update (self, dt: float) -> None:
        self.position+=self.velocity*dt

    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            pass
        else:
            log_event("asteroid_split")
            split_angle=random.uniform(20,50)
            
            newasteroid1_move=self.velocity.rotate(split_angle)
            newasteroid2_move=newasteroid1_move*-1
            
            self.radius=self.radius-ASTEROID_MIN_RADIUS
            
            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
            asteroid1.velocity = newasteroid1_move*1.2
            
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)
            asteroid2.velocity = newasteroid2_move*1.2




