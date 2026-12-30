from dataclasses import dataclass, field

from pygame.math import Vector2

from platformer.config.physics import TERMINAL_VELOCITY
from platformer.config.player import JUMP_FORCE, PLAYER_SIZE, PLAYER_SPEED


@dataclass
class Player:
    position: Vector2
    velocity: Vector2 = field(default_factory=Vector2)
    size: tuple[float, float] = PLAYER_SIZE
    max_fall_speed: float = TERMINAL_VELOCITY
    is_grounded: bool = False
    jump_force: float = JUMP_FORCE
    speed: float = PLAYER_SPEED
    facing: int = 1
    attack_timer: float = 0.0