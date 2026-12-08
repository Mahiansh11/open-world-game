"""Procedurally generated open world: terrain, decorations, collectibles."""
import math
import random

import pygame

GRASS = (86, 158, 74)
DIRT = (134, 100, 62)
WATER = (52, 110, 176)
SAND = (222, 200, 140)
FOREST = (56, 118, 54)
ROCK = (120, 120, 124)


def _value_noise(seed):
    """Tiny deterministic value-noise via hashed gradients on a grid."""
    rng = random.Random(seed)
    grid = {}
    step = 8

    def at(gx, gy):
        key = (gx, gy)
        if key not in grid:
            grid[key] = rng.random()
        return grid[key]

    def smooth(t):
        return t * t * (3 - 2 * t)

    def noise(x, y):
        gx, gy = math.floor(x / step), math.floor(y / step)
        fx, fy = smooth((x / step) % 1), smooth((y / step) % 1)
        a, b, c, d = at(gx, gy), at(gx + 1, gy), at(gx, gy + 1), at(gx + 1, gy + 1)
        return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

    return noise


class World:
    def __init__(self, seed=42, tile=48):
        self.tile = tile
        self.noise = _value_noise(seed)
        self.rng = random.Random(seed + 1)
        self.items = {}          # (tx, ty) -> item name
        self.trees = set()       # (tx, ty) blocked forest tiles
        self._spawn_items()

    # ----------------------------------------------------------- terrain
    def terrain_at(self, tx, ty):
        n = self.noise(tx * 1.0, ty * 1.0)
        if n < 0.35:
            return WATER
        if n < 0.40:
            return SAND
        if n > 0.68:
            return FOREST
        if n > 0.62:
            return ROCK
        return GRASS if n > 0.5 else DIRT

    def is_blocked(self, tx, ty):
        t = self.terrain_at(tx, ty)
        if t in (WATER,):
            return True
        return (tx, ty) in self.trees

    # ------------------------------------------------------------ spawns
    def _spawn_items(self):
        for _ in range(120):
            tx = self.rng.randint(-80, 80)
            ty = self.rng.randint(-80, 80)
            t = self.terrain_at(tx, ty)
            if t in (GRASS, SAND):
                self.items[(tx, ty)] = self.rng.choice(
                    ["Coin", "Gem", "Potion", "Herb"]
                )
        for _ in range(400):
            tx = self.rng.randint(-80, 80)
            ty = self.rng.randint(-80, 80)
            if self.terrain_at(tx, ty) == FOREST:
                self.trees.add((tx, ty))

    def collect_nearby_items(self, pos):
        """Remove + count items within pickup radius of world pos."""
        r = self.tile * 0.8
        got = 0
        for key in list(self.items):
            center = (key[0] * self.tile + self.tile / 2,
                      key[1] * self.tile + self.tile / 2)
            if math.hypot(center[0] - pos[0], center[1] - pos[1]) < r:
                del self.items[key]
                got += 1
        return got

    # -------------------------------------------------------------- draw
    def draw(self, screen, camera):
        t = self.tile
        x0, y0 = int(camera.x) // t, int(camera.y) // t
        cols = screen.get_width() // t + 2
        rows = screen.get_height() // t + 2
        for iy in range(y0 - 1, y0 + rows):
            for ix in range(x0 - 1, x0 + cols):
                rect = pygame.Rect(
                    ix * t - int(camera.x), iy * t - int(camera.y), t, t
                )
                screen.fill(self.terrain_at(ix, iy), rect)
                if (ix, iy) in self.trees:
                    cx, cy = rect.centerx, rect.centery
                    pygame.draw.rect(screen, (94, 62, 34), (cx - 3, cy, 6, 14))
                    pygame.draw.circle(screen, (34, 90, 40), (cx, cy - 6), 14)
                    pygame.draw.circle(screen, (46, 116, 52), (cx - 6, cy - 2), 10)

    def draw_items(self, screen, camera):
        t = self.tile
        colors = {"Coin": (250, 210, 60), "Gem": (170, 80, 230),
                  "Potion": (230, 60, 90), "Herb": (120, 220, 120)}
        for (tx, ty), name in self.items.items():
            px = tx * t - int(camera.x) + t // 2
            py = ty * t - int(camera.y) + t // 2
            if -40 < px < screen.get_width() + 40 and -40 < py < screen.get_height() + 40:
                pygame.draw.circle(screen, colors[name], (px, py), 7)
