from dataclasses import dataclass, field

from pygame import Surface


@dataclass
class Animation:
    frames: list[Surface]
    fps: float
    loop: bool

    _time: float = field(init=False, default=0.0)
    _index: int = field(init=False, default=0)

    def __post_init__(self) -> None:
        if not self.frames:
            raise ValueError("Массив спрайтов не должен быть пустым")
        if self.fps <= 0:
            raise ValueError("fps должен быть положительным")

    def update(self, dt:float) -> None:
        if dt <= 0:
            return
        self._time += dt
        frame_duration = 1.0 / self.fps

        while self._time >= frame_duration:
            self._time -= frame_duration
            self._index += 1
            if self._index >= len(self.frames):
                if self.loop:
                    self._index = 0
                else:
                    self._index = len(self.frames) - 1
                    self._time = 0.0
                    break

    def reset(self) -> None:
        self._time = 0.0
        self._index = 0

    @property
    def current_frame(self) -> Surface:
        return self.frames[self._index]