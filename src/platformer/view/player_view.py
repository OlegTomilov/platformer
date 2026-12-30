import pygame

from platformer.model.player import Player
from platformer.view.loader import EntitySprites


class PlayerView:
    def __init__(self, sprites: EntitySprites, debug: bool = False) -> None:
        self.sprites = sprites
        self.current = "idle"
        self.debug = debug

    def _select_state(self, player: Player) -> str:
        if player.attack_timer > 0:
            return "attack"
        
        if not player.is_grounded:
            return "jump"

        if player.velocity.x != 0:
            return "run"

        return "idle"

    def update(self, dt: float, player: Player) -> None:
        state = self._select_state(player)
        if state != self.current:
            self.sprites.animations[state].reset()
            self.current = state
        self.sprites.animations[self.current].update(dt)

    def draw(self, screen: pygame.Surface, player: Player) -> None:
        frame = self.sprites.animations[self.current].current_frame
        frame_w, frame_h = frame.get_size()
        if player.facing < 0:
            frame = pygame.transform.flip(frame, True, False)
        x = int(player.position.x + self.sprites.offset_x)
        y = int(player.position.y + player.size[1] - frame_h)

        screen.blit(frame, (x, y))

        if self.debug:
            pygame.draw.rect(
                screen, (255, 0, 0),
                (player.position.x, player.position.y, player.size[0], player.size[1]),
                1,
            )
