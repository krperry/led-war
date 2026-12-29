"""Draws LED War: a table with cards of light."""
import pygame

from cards import CardPanel
from device import CYAN
from panel import BLACK, RED, WHITE, YELLOW


class Board(CardPanel):
    CASE, TRIM = (74, 30, 30), (240, 150, 130)

    def war(self, surface, players, fighting) -> None:
        """One column for each player: the pile, and the cards laid."""
        wide = 1080 // len(players)
        for i, (name, left, up, down) in enumerate(players):
            x = 60 + i * wide
            middle = x + wide // 2
            self.text(surface, name, (middle, 156), 28)
            self.card(surface, (middle - 45, 180, 90, 126), None,
                      key=pygame.K_RETURN)
            self.text(surface, str(left), (middle, 326), 26,
                      self.lit(RED) if not self.contrast else WHITE)
            show = [None] * down + up[-4:] if len(up) > 1 else up
            self.row(surface, (x + 10, 400, wide - 20, 180), show,
                     wide=128, high=180)
        if fighting:
            self.text(surface, "WAR", (600, 366), 56, YELLOW)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (116, 46, 46), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for x, suit, color in ((170, "S", CYAN), (534, "H", RED)):
        pygame.draw.rect(big, color, (x, 260, 320, 470), 16,
                         border_radius=40)
        board.segments(big, x + 40, 310, "A", 70, color)
        board.pip(big, suit, (x + 170, 590), 90, color)
