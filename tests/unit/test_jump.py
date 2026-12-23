import pytest
from pygame.math import Vector2

from platformer.config.player import JUMP_FORCE
from platformer.model.player import Player
from platformer.systems.physics import apply_jump


@pytest.fixture
def player():
    return Player(position=Vector2(0, 0))

def test_jump_when_grounded(player):
    player.is_grounded = True
    player.velocity.y = 0.0

    apply_jump(player, True)

    assert player.velocity.y == pytest.approx(-JUMP_FORCE)

def test_jump_when_airborne(player):
    player.is_grounded = False
    player.velocity.y = 100.0

    apply_jump(player, True)

    assert player.velocity.y == pytest.approx(100.0)

def test_no_jump_without_intent(player):
    player.is_grounded = True
    player.velocity.y = 0.0

    apply_jump(player, False)

    assert player.velocity.y == pytest.approx(0.0)