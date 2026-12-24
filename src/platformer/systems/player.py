from collections.abc import Sequence

from platformer.model.player import Player
from platformer.systems.collision import Collidable
from platformer.systems.input import Intent
from platformer.systems.physics import apply_horizontal, apply_jump, step_physics


def update_player(player: Player, solids: Sequence[Collidable], dt: float, intent: Intent) -> None:
    apply_jump(player, intent.jump)
    apply_horizontal(player, intent.move_x)
    step_physics(player, solids, dt)