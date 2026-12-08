"""HUD: item counter, clock, prompts and dialogue box."""
import pygame


class HUD:
    def __init__(self, font):
        self.font = font
        self.dialogue = None

    def show_dialogue(self, text):
        self.dialogue = text

    def draw(self, screen, items, time_of_day, nearby_npc):
        sw = screen.get_width()
        # Items counter
        screen.blit(self.font.render(f"Items: {items}", True, (255, 255, 255)),
                    (16, 14))
        # Clock
        hours = (time_of_day * 24 + 6) % 24
        phase = ("Day" if 6 <= hours < 18 else "Night")
        screen.blit(self.font.render(
            f"Time: {int(hours):02d}:00 ({phase})", True, (255, 255, 255)),
            (16, 44))
        # Interaction prompt
        if nearby_npc:
            text = f"[E] Talk to {nearby_npc.name}"
            surf = self.font.render(text, True, (255, 240, 120))
            screen.blit(surf, (sw // 2 - surf.get_width() // 2, sw // 4))
        # Dialogue box
        if self.dialogue:
            box = pygame.Rect(40, screen.get_height() - 90, sw - 80, 56)
            pygame.draw.rect(screen, (20, 22, 34), box, border_radius=8)
            pygame.draw.rect(screen, (180, 180, 200), box, 2, border_radius=8)
            screen.blit(self.font.render(self.dialogue, True, (240, 240, 240)),
                        (box.x + 14, box.y + 14))
