
from collections.abc import Sequence

from platformer.config.physics import GRAVITY
from platformer.systems import collision


def apply_gravity(entity: collision.PhysicsBody, dt:float) -> None:
    entity.velocity.y += GRAVITY * dt
    if entity.velocity.y > entity.max_fall_speed:
        entity.velocity.y = entity.max_fall_speed

def move_x(entity: collision.PhysicsBody, dt: float) -> None:
    entity.position.x += entity.velocity.x * dt

def move_y(entity: collision.PhysicsBody, dt: float) -> None:
    entity.position.y += entity.velocity.y * dt

def apply_jump(entity: collision.Jumpable, jump: bool) -> None:
    if jump and entity.is_grounded:
        entity.velocity.y = -entity.jump_force

def apply_horizontal(entity: collision.HorizontalBody, move_x: float) -> None:
    entity.velocity.x = move_x * entity.speed

def step_physics(
        entity: collision.PhysicsBody,
        solids: Sequence[collision.Collidable],
        dt: float,
    ) -> None:
    apply_gravity(entity, dt)
    move_x(entity, dt)
    collision.resolve_horizontal(entity, solids)
    move_y(entity, dt)
    collision.resolve_vertical(entity, solids)

