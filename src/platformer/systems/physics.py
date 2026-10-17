from typing import Protocol

from pygame.math import Vector2

from platformer.config.physics import GRAVITY


class Movable(Protocol):
    velocity: Vector2
    position: Vector2

class Fallable(Protocol):
    velocity: Vector2
    max_fall_speed: float

def apply_gravity(entity: Fallable, dt:float) -> None:
    entity.velocity.y += GRAVITY * dt
    if entity.velocity.y > entity.max_fall_speed:
        entity.velocity.y = entity.max_fall_speed

def apply_velocity(entity: Movable, dt: float) -> None:
    entity.position += entity.velocity * dt