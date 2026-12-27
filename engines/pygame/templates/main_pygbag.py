"""Minimal async pygame-ce + pygbag starter template (desktop + WebAssembly/itch.io).

Run locally:  python3 main_pygbag.py
Build web:    pygbag .   (opens http://localhost:8000; zip build/web for itch.io)
"""

from __future__ import annotations
import asyncio
import pygame

WIDTH, HEIGHT = 960, 540
BG_COLOR = (22, 26, 38)
PLAYER_COLOR = (94, 214, 173)
HUD_COLOR = (240, 244, 248)
PLAYER_SPEED = 280.0


class GameWorld:
    def __init__(self, width: int = WIDTH, height: int = HEIGHT) -> None:
        self.width = width
        self.height = height
        self.player = pygame.FRect(width * 0.5 - 24, height * 0.5 - 24, 48, 48)
        self.score = 0
        self.elapsed = 0.0

    def update(self, dt: float, dx: float = 0.0, dy: float = 0.0) -> None:
        self.elapsed += dt
        self.player.x = max(0.0, min(self.width - self.player.w, self.player.x + dx * PLAYER_SPEED * dt))
        self.player.y = max(0.0, min(self.height - self.player.h, self.player.y + dy * PLAYER_SPEED * dt))

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(BG_COLOR)
        pygame.draw.rect(surface, (42, 50, 72), pygame.Rect(24, 24, self.width - 48, self.height - 48), width=3, border_radius=8)
        pygame.draw.rect(surface, PLAYER_COLOR, self.player, border_radius=8)
        pygame.draw.rect(surface, HUD_COLOR, pygame.Rect(36, 36, 140, 14), border_radius=4)


async def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("My Grok Bot Game")
    clock = pygame.time.Clock()
    world = GameWorld(WIDTH, HEIGHT)
    running = True

    while running:
        dt = min(clock.tick(60) / 1000.0, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        dx = float(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - float(keys[pygame.K_LEFT] or keys[pygame.K_a])
        dy = float(keys[pygame.K_DOWN] or keys[pygame.K_s]) - float(keys[pygame.K_UP] or keys[pygame.K_w])
        world.update(dt, dx, dy)
        world.draw(screen)
        pygame.display.flip()

        # Mandatory yield for pygbag WebAssembly browser event loop
        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
