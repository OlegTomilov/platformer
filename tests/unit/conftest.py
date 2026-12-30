import pytest
from pygame.math import Vector2

from platformer.model.platform import Platform
from platformer.model.player import Player


@pytest.fixture
def player():
    return Player(position=Vector2(0, 0))

@pytest.fixture
def platform():
    return Platform(position=Vector2(0, 0))

@pytest.fixture
def wall():
    return Platform(position=Vector2(0, 0), size=(40.0, 200.0))

