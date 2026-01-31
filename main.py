import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event

# classes criadas para o jogo
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    print("Starting Asteroids with pygame version: " + pygame.version.ver)
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # criação de grupos de objetos
    updatable = pygame.sprite.Group() # objetos que podem ser atualizados
    drawable = pygame.sprite.Group() # objetos que podem ser desenhados
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # adiciono a classe Player para pertencer aos dois grupos
    Player.containers = (updatable, drawable)
    # adicione a classe Asteroid em 3 grupos
    Asteroid.containers = (asteroids, updatable, drawable)
    # AsteroidField é apenas updatable
    AsteroidField.containers = (updatable,)
    # Shot é shots, updatable e drawable
    Shot.containers = (shots, updatable, drawable)

    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt) # tudo que está no grupo será atualizado com esse parâmetro
        
        # checa se a nave bateu no asteroid
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        # pausar o jogo cada 1/60 de segundo, SCREEN_HEIGHT / 2)
        dt = clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
