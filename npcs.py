"""NPCs scattered across the world with simple dialogue."""
import math
import random

import pygame

DIALOGUES = [
    "Welcome traveller! Beware the deep waters.",
    "They say gems glitter near the forests...",
    "The night falls fast here. Keep moving!",
    "I once collected 42 coins in a single day.",
    "Press E near me anytime, friend.",
]


class NPC:
    def __init__(self, x, y, name):
        self.x, self.y, self.name = x, y, name
        self.line = random.choice(DIALOGUES)

    def pos(self):
        return (self.x, self.y)

    def talk(self, _player):
        return f"{self.name}: {self.line}"


class NPCManager:
    def __init__(self, world, seed=42, count=12):
        self.npcs = []
        rng = random.Random(seed + 7)
        names = ["Aria", "Bo", "Cleo", "Dax", "Ema", "Finn",
                 "Gus", "Hana", "Ivo", "Juno", "Kai", "Lena"]
        placed = 0
        while placed < count:
            tx, ty = rng.randint(-60, 60), rng.randint(-60, 60)
            t = world.terrain_at(tx, ty)
            if t in ("GRASS", "SAND") and (tx, ty) not in world.items:
                tsize = world.tile
                self.npcs.append(
                    NPC(tx * tsize + tsize / 2, ty * tsize + tsize / 2,
                        names[placed % len(names)])
                )
                placed += 1

    def nearest(self, pos, radius=90):
        best, best_d = None, radius
        for npc in self.npcs:
            d = math.hypot(npc.x - pos[0], npc.y - pos[1])
            if d < best_d:
                best, best_d = npc, d
        return best

    def draw(self, screen, camera):
        sw, sh = screen.get_size()
        for npc in self.npcs:
            px = int(npc.x - camera.x + sw / 2)
            py = int(npc.y - camera.y + sh / 2)
            if -40 < px < sw + 40 and -40 < py < sh + 40:
                pygame.draw.circle(screen, (70, 120, 240), (px, py), 13)
                pygame.draw.circle(screen, (30, 50, 90), (px, py), 13, 2)
