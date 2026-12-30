import pytest
from pygame.math import Vector2

from platformer.config.player import ATTACK_DURATION
from platformer.systems import player as pl
from platformer.systems.input import Intent


def test_attack_starts_on_intent(player):
    intent = Intent(attack= True)

    pl.update_attack(player=player, intent=intent, dt=0.0)

    assert player.attack_timer == pytest.approx(ATTACK_DURATION)

def test_attack_timer_decreases(player):
    player.attack_timer = ATTACK_DURATION

    pl.update_attack(player=player, intent=Intent(), dt=0.1)

    assert player.attack_timer == pytest.approx(ATTACK_DURATION - 0.1)

def test_attack_timer_clamps_to_zero(player):
    player.attack_timer = 0.05

    pl.update_attack(player=player, intent=Intent(), dt=0.05)

    assert player.attack_timer == pytest.approx(0.0)

def test_attack_retrigger_ignored_during_attack(player):
    player.attack_timer = ATTACK_DURATION
    intent=Intent(attack=True)
    dt = 0.05

    pl.update_attack(player=player, intent=intent, dt=dt)

    assert player.attack_timer == pytest.approx(ATTACK_DURATION - dt)

def test_horizontal_move_blocked_during_attack(player):
    player.attack_timer = 0.2

    pl.update_player(player=player, solids=[], dt=0.016, intent=Intent(move_x=1.0))

    assert player.velocity.x == pytest.approx(0.0)

def test_jump_blocked_during_attack(player):
    player.attack_timer = 0.2
    player.is_grounded = True
    player.velocity = Vector2(0, 0)

    pl.update_player(player=player, solids=[], dt=0.016, intent=Intent(jump=True))

    assert player.velocity.y >= 0.0

def test_move_restored_after_attack(player):
    player.attack_timer = 0.0

    pl.update_player(player=player, solids=[], dt=0.016, intent=Intent(move_x=1.0))

    assert player.velocity.x == pytest.approx(player.speed)



