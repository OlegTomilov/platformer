from collections.abc import Sequence

from platformer.config import player as pl
from platformer.model.player import Player
from platformer.systems.collision import Collidable
from platformer.systems.input import Intent
from platformer.systems.physics import apply_horizontal, apply_jump, step_physics


def update_player(player: Player, solids: Sequence[Collidable], dt: float, intent: Intent) -> None:
    update_attack(player, dt, intent)
    if player.attack_timer > 0:
        apply_horizontal(player, 0.0)
    else:    
        apply_jump(player, intent.jump)
        update_facing(player, intent.move_x)
        apply_horizontal(player, intent.move_x)
    step_physics(player, solids, dt)

def update_facing(player: Player, move_x: float) -> None:
    if move_x > 0:
        player.facing = 1
    elif move_x < 0:
        player.facing = -1

def update_attack(player: Player, dt: float, intent: Intent) -> None:
    if player.attack_timer > 0:
        player.attack_timer = max(0.0, player.attack_timer - dt)

    if intent.attack and player.attack_timer <= 0:
        player.attack_timer = pl.ATTACK_DURATION

    
        