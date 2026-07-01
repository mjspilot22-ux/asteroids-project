import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
  
  
   
   # game loop 

    while True:
        log_state()
        dt = pygame.time.Clock().tick(60) / 1000.0
        updatable.update(dt)
        screen.fill(("black"))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for draw in drawable:
            draw.draw(screen)       
        pygame.display.flip()


if __name__ == "__main__":
    main()
