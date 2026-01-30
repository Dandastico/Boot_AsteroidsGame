import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state  
from player import Player

def main():
    pygame.init()
    print("Starting Asteroids with pygame version: " + pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player.draw(screen)
        player.update(dt)
        pygame.display.flip()
        # pausar o jogo cada 1/60 de segundo, SCREEN_HEIGHT / 2)
        
        dt = clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
