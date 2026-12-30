from collections.abc import Sequence
from dataclasses import dataclass

import pygame
from pygame.event import Event


@dataclass
class Intent: 
    jump: bool = False
    move_x: float = 0.0
    attack: bool = False

def build_intent(events: Sequence[Event]) -> Intent:
    keys = pygame.key.get_pressed()
    move_x = 0.0
    jump = False
    attack = any(e.type == pygame.KEYDOWN and e.key == pygame.K_e for e in events)

    for event in events:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            jump = True
        
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        move_x -= 1.0
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        move_x += 1.0
            

    return Intent(jump=jump, move_x=move_x, attack=attack)

    