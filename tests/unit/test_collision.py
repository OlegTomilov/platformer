import pytest
from pygame.math import Vector2

from platformer.config.player import PLAYER_SIZE
from platformer.model.platform import Platform
from platformer.model.player import Player
from platformer.systems.collision import overlaps, resolve_vertical


@pytest.fixture
def player():
    return Player(position=Vector2(0, 0))

@pytest.fixture
def platform():
    return Platform(position=Vector2(0, 0))

def test_falls_on_platform(player, platform):
    player.position = Vector2(100, 190)
    player.velocity.y = 500.0
    platform.position = Vector2(100, 200)

    resolve_vertical(player, [platform])

    assert player.position.y == pytest.approx(200.0 - PLAYER_SIZE[1])
    assert player.velocity.y == pytest.approx(0.0)
    assert player.is_grounded is True
    assert player.position.x == pytest.approx(100)

def test_no_collision(player, platform):
    player.position = Vector2(100, 100)
    player.velocity.y = 500.0
    platform.position = Vector2(1000, 1000)
    player.is_grounded = True

    resolve_vertical(player, [platform])

    assert player.position.y == pytest.approx(100.0)
    assert player.velocity.y == pytest.approx(500.0)
    assert player.is_grounded is False

def test_moving_up_ignores_platform(player, platform):
    player.position = Vector2(100, 160)
    player.velocity.y = -500.0
    platform.position = Vector2(100, 200)

    resolve_vertical(player, [platform])

    assert player.position.y == pytest.approx(160.0)
    assert player.velocity.y == pytest.approx(-500.0)
    assert player.is_grounded is False

def test_stays_grounded_on_next_frame(player, platform):
    player.position = Vector2(100, 190)
    player.velocity.y = 500.0
    platform.position = Vector2(100, 200)

    resolve_vertical(player, [platform])
    player.velocity.y += 100
    player.position.y += player.velocity.y * 0.016
    resolve_vertical(player, [platform])

    assert player.position.y == pytest.approx(140.0)
    assert player.velocity.y == 0.0
    assert player.is_grounded is True

def test_overlaps_touching_edges():
    a_pos = Vector2(0, 0)
    a_size = (100.0, 100.0)

    b_pos = Vector2(100, 0)
    b_size = (100.0, 100.0)

    result_none_overlaps = overlaps(a_pos, a_size, b_pos, b_size)
    a_pos = Vector2(50, 0)
    result_overlaps = overlaps(a_pos, a_size, b_pos, b_size)

    assert result_none_overlaps is False
    assert result_overlaps is True


