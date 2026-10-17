from dataclasses import dataclass

from pygame.math import Vector2

from platformer.config.platform import DEFAULT_SIZE


@dataclass
class Platform:
    position:Vector2
    size: tuple[float, float] = DEFAULT_SIZE