from collections.abc import Sequence
from typing import Protocol

from pygame.math import Vector2


class Collidable(Protocol):
    position: Vector2
    size: tuple[float, float]

class PhysicsBody(Collidable, Protocol):
    is_grounded: bool
    velocity: Vector2
    max_fall_speed: float

class Jumpable(PhysicsBody, Protocol):
    jump_force: float

class HorizontalBody(PhysicsBody, Protocol):
    speed: float


def overlaps(
        a_pos: Vector2, a_size: tuple[float, float],
        b_pos: Vector2, b_size: tuple[float, float]
) -> bool:
    return (
        a_pos.x < b_pos.x + b_size[0]
        and a_pos.x + a_size[0] > b_pos.x
        and a_pos.y < b_pos.y + b_size[1]
        and a_pos.y + a_size[1] > b_pos.y
    )

def resolve_vertical(entity: PhysicsBody, solids: Sequence[Collidable]) -> None:
    entity.is_grounded = False
    if entity.velocity.y <= 0:
        return

    for solid in solids:
        if overlaps(entity.position, entity.size, solid.position, solid.size):
            entity.position.y = solid.position.y - entity.size[1]
            entity.velocity.y = 0.0
            entity.is_grounded = True
            return

def resolve_horizontal(entity: PhysicsBody, solids: Sequence[Collidable]) -> None:
    if entity.velocity.x == 0:
        return

    for solid in solids:
        if overlaps(entity.position, entity.size, solid.position, solid.size):
            if entity.velocity.x > 0:
                entity.position.x = solid.position.x - entity.size[0]
            elif entity.velocity.x < 0:
                entity.position.x = solid.position.x + solid.size[0]

            entity.velocity.x = 0.0
            return