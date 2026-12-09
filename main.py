"""Open-World Adventure - A 2D open-world exploration game.

Run: python main.py
Controls: WASD / Arrow keys to move, E to interact, ESC to quit.
"""
import sys

import pygame

from world import World
from player import Player
from npcs import NPCManager
from ui import HUD

TILE = 48
SCREEN_W, SCREEN_H = 1024, 768
FPS = 240
DAY_LENGTH = 60  # seconds for a full day-night cycle


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.display.set_caption("Open-World Adventure")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 22)
        self.world = World(seed=42, tile=TILE)
        self.player = Player(self.world, SCREEN_W // 2, SCREEN_H // 2)
        self.npcs = NPCManager(self.world, seed=42)
        self.hud = HUD(self.font)
        self.time_of_day = 0.0  # 0..1
        self.items_collected = 0
        self.nearby_npc = None
        self.running = True

    # ------------------------------------------------------------------ loop
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            self.handle_events()
            self.update(dt)
            self.draw()
        pygame.quit()
        sys.exit(0)

    # --------------------------------------------------------------- events
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_e and self.nearby_npc:
                    msg = self.nearby_npc.talk(self.nearby_npc)
                    self.hud.show_dialogue(msg)

    # --------------------------------------------------------------- update
    def update(self, dt):
        self.time_of_day = (self.time_of_day + dt / DAY_LENGTH) % 1.0
        keys = pygame.key.get_pressed()
        self.player.update(keys, dt)
        collected = self.world.collect_nearby_items(self.player.center)
        self.items_collected += collected
        self.nearby_npc = self.npcs.nearest(self.player.center)

    # ----------------------------------------------------------------- draw
    def draw(self):
        self.world.draw(self.screen, self.player.camera)
        self.npcs.draw(self.screen, self.player.camera)
        self.world.draw_items(self.screen, self.player.camera)
        self.player.draw(self.screen)
        self._apply_night_overlay()
        self.hud.draw(
            self.screen,
            items=self.items_collected,
            time_of_day=self.time_of_day,
            nearby_npc=self.nearby_npc,
        )
        pygame.display.flip()

    def _apply_night_overlay(self):
        # Simple day/night tint: darkest at 0.0, brightest around 0.5
        brightness = 0.5 - 0.5 * (2 * abs(self.time_of_day - 0.5) - 0.5)
        alpha = int(max(0, min(140, (1 - brightness) * 220)))
        if alpha > 8:
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill((10, 15, 40, alpha))
            self.screen.blit(overlay, (0, 0))


if __name__ == "__main__":
    Game().run()
