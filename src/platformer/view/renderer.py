
import pygame

from platformer.model.platform import Platform
from platformer.model.player import Player

PLAYER_COLOR = (200, 100, 100)
PLATFORM_COLOR = (100, 100, 100)

def draw_player(screen: pygame.Surface, player: Player) -> None:
    rect = pygame.Rect(player.position.x, player.position.y, *player.size)
    pygame.draw.rect(screen, PLAYER_COLOR, rect)

def draw_platform(screen: pygame.Surface, platform: Platform) -> None:
    rect = pygame.Rect(platform.position.x, platform.position.y, *platform.size)
    pygame.draw.rect(screen, PLATFORM_COLOR, rect)