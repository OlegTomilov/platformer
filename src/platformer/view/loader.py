import io
import tomllib
from dataclasses import dataclass
from importlib.resources import files

import pygame

from platformer.view.animation import Animation


@dataclass 
class EntitySprites:
    animations: dict[str, Animation]
    offset_x: float
    offset_y: float

def load_entity(name: str) -> EntitySprites:
    folder = files("platformer") / "assets" / name
    data = tomllib.loads((folder / "sprite.toml").read_text(encoding="utf-8"))

    defaults = data["defaults"]
    offset = data["offset"]
    render = data["render"]
    anim_sections = data.get("animations", {})

    subdirs = sorted(
            (p.name for p in folder.iterdir() if p.is_dir()),
        )

    for section_name in anim_sections:
        if section_name not in subdirs:
            raise ValueError(
                f"Указанная секция анимации '{section_name}' не нашел совпадения в папке '{name}'"
            )

    animations: dict[str, Animation] = {}
    for anim_name in subdirs:
        sub = folder / anim_name
        png_files = sorted(
            (p for p in sub.iterdir() if p.name.endswith(".png")),
            key=lambda p: p.name,
        )
        if not png_files:
            raise ValueError(f"Не найдено PNG спрайта в '{name}/{anim_name}'")

        frames = [
            pygame.transform.scale_by(
                pygame.image.load(io.BytesIO(p.read_bytes())).convert_alpha(),
                render["scale"]
            )
            for p in png_files
        ]
        section = anim_sections.get(anim_name, {})
        fps = section.get("fps", defaults["fps"])
        loop = section.get("loop", defaults["loop"])
        animations[anim_name] = Animation(frames, fps, loop)

    return EntitySprites(
        animations=animations,
        offset_x=offset["x"],
        offset_y=offset["y"]
    )