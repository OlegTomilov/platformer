from collections.abc import Sequence
from dataclasses import dataclass

import pygame
from pygame.event import Event


@dataclass
class Intent: 
    jump: bool = False

def build_intent(events: Sequence[Event]) -> Intent:
    for event in events:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            return Intent(jump=True)

    return Intent()

    