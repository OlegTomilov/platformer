import pygame
from pygame.math import Vector2

from platformer.config.display import FPS, SCREEN_HEIGHT, SCREEN_TITLE, SCREEN_WIDTH
from platformer.model.platform import Platform
from platformer.model.player import Player
from platformer.systems.physics import apply_gravity, apply_velocity
from platformer.view.renderer import draw_platform, draw_player


def main() -> None:
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    pygame.display.set_caption(SCREEN_TITLE)
    clock = pygame.time.Clock()
    player = Player(position=Vector2(SCREEN_WIDTH/2, 0))
    platform = Platform(position=Vector2(SCREEN_WIDTH/4, SCREEN_HEIGHT*0.75))
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        apply_gravity(player, dt)
        apply_velocity(player, dt)

        screen.fill((0, 0, 0))
        draw_platform(screen, platform)
        draw_player(screen, player)
        pygame.display.flip()

    pygame.quit()
