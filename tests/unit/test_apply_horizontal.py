import pytest
from pygame.math import Vector2

from platformer.config.player import PLAYER_SIZE, PLAYER_SPEED
from platformer.systems.collision import resolve_horizontal
from platformer.systems.physics import apply_horizontal, step_physics


@pytest.mark.parametrize("move_x, expected", [
    (-1.0, -PLAYER_SPEED),
    (0.0, 0.0),
    (1.0, PLAYER_SPEED)
])
def test_apply_horizontal(player, move_x, expected):
    apply_horizontal(player, move_x)
    assert player.velocity.x == pytest.approx(expected)

def test_resolve_horizontal_right_hits_wall(player, wall):
    player.position = Vector2(190, 100)
    player.velocity.x = 300.0
    wall.position = Vector2(200, 100)

    resolve_horizontal(player, [wall])

    assert player.position.x == pytest.approx(200.0 - PLAYER_SIZE[0])
    assert player.velocity.x == 0.0

def test_resolve_horizontal_left_hits_wall(player, wall):
    player.position = Vector2(210, 100)
    player.velocity.x = -300.0
    wall.position = Vector2(200, 100)

    resolve_horizontal(player, [wall])

    assert player.position.x == pytest.approx(wall.position.x + wall.size[0])
    assert player.velocity.x == 0.0

def test_fall_beside_wall_no_teleport(player, wall):
    player.position = Vector2(195, 100)
    player.velocity = Vector2(300, 500)

    step_physics(player, [wall], 0.016)

    assert player.position.y > wall.position.y
    assert player.is_grounded is False