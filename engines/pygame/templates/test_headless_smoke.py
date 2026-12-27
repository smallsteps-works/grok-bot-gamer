"""Headless pytest smoke, frame-variance & PNG screenshot capture harness for pygame-ce.

Run headlessly on Linux/CI:
    SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy pytest -q
"""

from __future__ import annotations
import os
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
from main_pygbag import GameWorld, HEIGHT, WIDTH


def test_headless_boot_movement_and_screenshot(tmp_path: Path) -> None:
    pygame.init()
    try:
        surface = pygame.Surface((WIDTH, HEIGHT))
        world = GameWorld(WIDTH, HEIGHT)
        start_x = world.player.x

        # Simulate 60 frames (1 second at 60 FPS) moving right
        for _ in range(60):
            world.update(1.0 / 60.0, dx=1.0, dy=0.0)
        assert world.player.x > start_x, "Player did not move right under input"

        # Render and verify frame is non-blank (at least 3 distinct colors)
        world.draw(surface)
        sampled_colors = {
            surface.get_at((x, y))[:3]
            for x in range(0, WIDTH, 24)
            for y in range(0, HEIGHT, 24)
        }
        assert len(sampled_colors) >= 3, f"Frame looks blank/single-color: {sampled_colors}"

        # Save PNG artifact for visual / HUD legibility inspection
        shot = tmp_path / "frame_60.png"
        pygame.image.save(surface, str(shot))
        assert shot.is_file() and shot.stat().st_size > 500
    finally:
        pygame.quit()
