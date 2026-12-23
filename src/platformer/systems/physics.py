
from collections.abc import Sequence

from platformer.config.physics import GRAVITY
from platformer.systems.collision import Collidable, Jumpable, PhysicsBody, resolve_vertical


def apply_gravity(entity: PhysicsBody, dt:float) -> None:
    entity.velocity.y += GRAVITY * dt
    if entity.velocity.y > entity.max_fall_speed:
        entity.velocity.y = entity.max_fall_speed

def apply_velocity(entity: PhysicsBody, dt: float) -> None:
    entity.position += entity.velocity * dt

def apply_jump(entity: Jumpable, jump: bool) -> None:
    if jump and entity.is_grounded:
        entity.velocity.y = -entity.jump_force

def step_physics(
        entity: PhysicsBody,
        solids: Sequence[Collidable],
        dt: float,
    ) -> None:
    apply_gravity(entity, dt)
    apply_velocity(entity, dt)
    resolve_vertical(entity, solids)

