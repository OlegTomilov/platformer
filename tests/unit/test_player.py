import pytest
from pygame.math import Vector2

from platformer.config.physics import GRAVITY, TERMINAL_VELOCITY
from platformer.systems.physics import apply_gravity, move_y


def test_gravity(player):
    apply_gravity(player, 0.5)
    assert player.velocity.y == pytest.approx(GRAVITY*0.5)

def test_velocity(player):
    player.velocity = Vector2(0.0, 100.0)
    move_y(player, 1.0)
    assert player.position.y == pytest.approx(100.0)

def test_max_velocity(player):
    apply_gravity(player, 10.0)
    assert player.velocity.y == pytest.approx(TERMINAL_VELOCITY)