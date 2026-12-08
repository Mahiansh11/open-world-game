"""Player entity with camera-following movement and collision."""
import pygame

SPEED = 240.0  # px per second


class Player:
    def __init__(self, world, screen_w_center, screen_h_center):
        self.world = world
        self.x = float(screen_w_center)
        self.y = float(screen_h_center)
        self.size = 28
        # Camera starts so the player is centered at spawn.
        self.camera = type("Cam", (), {"x": self.x, "y": self.y})()

    @property
    def center(self):
        return (self.x, self.y)

    def update(self, keys, dt):
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (
            keys[pygame.K_a] or keys[pygame.K_LEFT]
        )
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (
            keys[pygame.K_w] or keys[pygame.K_UP]
        )
        dist = SPEED * dt
        self._try_move(dx * dist, 0)
        self._try_move(0, dy * dist)
        # Keep camera centered on player.
        self.camera.x = self.x
        self.camera.y = self.y

    def _try_move(self, mx, my):
        t = self.world.tile
        nx, ny = self.x + mx, self.y + my
        half = self.size / 2
        corners = [(nx + sx * half, ny + sy * half)
                   for sx in (-1, 1) for sy in (-1, 1)]
        for cx, cy in corners:
            if self.world.is_blocked(int(cx // t), int(cy // t)):
                return  # blocked by water/tree/rock
        self.x, self.y = nx, ny

    def draw(self, screen):
        px = int(self.x - self.camera.x + screen.get_width() / 2)
        py = int(self.y - self.camera.y + screen.get_height() / 2)
        pygame.draw.circle(screen, (240, 90, 70), (px, py), self.size // 2)
        pygame.draw.circle(screen, (60, 40, 30), (px, py), self.size // 2, 2)
