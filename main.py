
import pygame
from logger import log_state

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print("Screen width: 1280")
    print("Screen height: 720")
   
    pygame.init()
    screen = pygame.display.set_mode((1280,720))
    while True:
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black", rect=None, special_flags=0)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

if __name__ == "__main__":
    main()
