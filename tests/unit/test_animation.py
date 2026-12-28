import pytest
from pygame import Surface

from platformer.systems.player import update_facing
from platformer.view.animation import Animation


@pytest.fixture
def animation():
    frames = [Surface((10, 10)) for _ in range(3)]
    return Animation(frames, fps=10.0, loop=True)

def test_loop_advanced_and_wraps(animation):
    animation.update(0.1)
    assert animation.current_frame is animation.frames[1]

    animation.update(0.1)
    assert animation.current_frame is animation.frames[2]

    animation.update(0.1)
    assert animation.current_frame is animation.frames[0]

def test_loop_handles_large_dt(animation):
    animation.update(10)

    assert animation.current_frame in animation.frames

def test_no_loop_stops_at_last_frame():
    frames = [Surface((10, 10)) for _ in range(3)]
    anim = Animation(frames, fps=10.0, loop=False)

    anim.update(10.0)
    assert anim.current_frame is anim.frames[-1]

    anim.update(1.0)
    assert anim.current_frame is anim.frames[-1]

def test_reset_returns_to_first_frame(animation):
    animation.update(0.1)
    assert animation.current_frame is animation.frames[1]

    animation.reset()
    assert animation.current_frame is animation.frames[0]

def test_validates_arguments():
    with pytest.raises(ValueError):
        Animation([], fps=10.0, loop=True)

    with pytest.raises(ValueError):
        Animation([Surface((10, 10))], fps=-1.0, loop=True)

def test_update_facing_direction(player):
    player.facing = -1
    update_facing(player, 1.0)
    assert player.facing == 1

    update_facing(player, -1.0)
    assert player.facing == -1

    update_facing(player, 0.0)
    assert player.facing == -1
