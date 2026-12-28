import pygame
from pygame.math import Vector2

from platformer.config.display import FPS, SCREEN_HEIGHT, SCREEN_TITLE, SCREEN_WIDTH
from platformer.model.platform import Platform
from platformer.model.player import Player
from platformer.systems.input import build_intent
from platformer.systems.player import update_player
from platformer.view.loader import load_entity
from platformer.view.player_view import PlayerView
from platformer.view.renderer import draw_platform


def main() -> None:
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    pygame.display.set_caption(SCREEN_TITLE)
    clock = pygame.time.Clock()
    player = Player(position=Vector2(SCREEN_WIDTH/2, -5))
    player_view = PlayerView(load_entity("player"), debug=True)
    platform = Platform(position=Vector2(SCREEN_WIDTH/2, SCREEN_HEIGHT*0.75))
    wall = Platform(position=Vector2(SCREEN_WIDTH - 150, SCREEN_HEIGHT * 0.7), size = (40.0, 200.0))
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        events = pygame.event.get()
        intent = build_intent(events)
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        update_player(player, [platform, wall], dt, intent)

        screen.fill((0, 0, 0))
        draw_platform(screen, platform)
        draw_platform(screen, wall)
        player_view.update(dt, player)
        player_view.draw(screen, player)
        pygame.display.flip()

    pygame.quit()
