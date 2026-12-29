"""Draws the old handhelds: cases, keys, windows and lights.

This file is the same in all games that have it. A key that is drawn with a
key code can be clicked with the mouse.
"""
import pygame

import panel
from panel import BLACK, RED, WHITE, YELLOW, Panel

GREEN, CYAN, AMBER = (90, 255, 130), (110, 240, 255), (255, 176, 60)
GREY, SILVER = (120, 122, 130), (196, 198, 204)
panel.SEGMENTS.update({
    "A": "abcefg", "B": "cdefg", "C": "adef", "D": "bcdeg", "E": "adefg",
    "F": "aefg", "G": "acdef", "H": "bcefg", "I": "ef", "J": "bcde",
    "K": "aceg", "L": "def", "M": "abcef", "N": "ceg", "O": "cdeg",
    "P": "abefg", "Q": "abcfg", "R": "eg", "S": "acdfg", "T": "defg",
    "U": "bcdef", "V": "cde", "W": "bcdefg", "X": "bcefg", "Y": "bcdfg",
    "=": "dg", "#": "abcdefg", "_": "d", "?": "abeg", "!": "bc"})


class Device(Panel):
    hot: list = []                       # (rectangle, key) for the mouse

    def body(self, surface, rect, color, trim=None, radius=40) -> None:
        """The plastic case."""
        rect = pygame.Rect(rect)
        plain = self.contrast
        pygame.draw.rect(surface, BLACK if plain else tuple(
            c * 6 // 10 for c in color), rect.move(0, 6),
            border_radius=radius)
        pygame.draw.rect(surface, BLACK if plain else color, rect,
                         border_radius=radius)
        pygame.draw.rect(surface, WHITE if plain else (
            trim or tuple(min(255, c + 45) for c in color)), rect, 3,
            border_radius=radius)

    def lens(self, surface, rect, trim=(70, 70, 76), radius=8) -> None:
        """A dark window with lights behind it."""
        pygame.draw.rect(surface, BLACK, rect, border_radius=radius)
        pygame.draw.rect(surface, WHITE if self.contrast else trim, rect, 3,
                         border_radius=radius)

    def key(self, surface, rect, label, key=None, color=(236, 234, 226),
            ink=(20, 20, 24), size=20, lit=False, round_=False,
            under="") -> None:
        """A button of the handheld."""
        rect = pygame.Rect(rect)
        radius = min(rect.w, rect.h) // 2 if round_ else 8
        if self.contrast:
            color, ink = (YELLOW, BLACK) if lit else (BLACK, WHITE)
        elif lit:
            color = tuple(min(255, c + 70) for c in color)
        pygame.draw.rect(surface, tuple(c // 2 for c in color),
                         rect.move(0, 4), border_radius=radius)
        pygame.draw.rect(surface, color, rect, border_radius=radius)
        if self.contrast or lit:
            pygame.draw.rect(surface, WHITE, rect, 3, border_radius=radius)
        lines = label.split("\n")
        for i, line in enumerate(lines):
            self.text(surface, line, (rect.centerx, rect.centery + (
                i - (len(lines) - 1) / 2) * (size + 2)), size, ink)
        if under:
            self.text(surface, under, (rect.centerx, rect.bottom + 14), 14,
                      WHITE)
        if key is not None:
            self.hot.append((rect, key))

    def lamp(self, surface, place, on, color=RED, size=11,
             label="") -> None:
        """A light that is on or off."""
        if on:
            self.light(surface, place, "dot", color, size)
        else:
            pygame.draw.circle(surface, (90, 90, 90) if self.contrast
                               else (48, 24, 28), place, size - 2, 2)
        if label:
            self.text(surface, label, (place[0], place[1] + size + 14), 15)

    def segments(self, surface, x, y, text, size=20, color=RED) -> None:
        """Letters and numbers of seven segments in any colour."""
        before, panel.RED = panel.RED, color
        self.digits(surface, x, y, text, size)
        panel.RED = before

    def segments_width(self, text, size) -> int:
        thick = max(3, size // 5)
        return sum(thick * 3 if c == ":" else size + thick * 3 for c in text)

    def segments_at(self, surface, center, text, size=20, color=RED) -> None:
        width = self.segments_width(text, size) - max(3, size // 5) * 2
        self.segments(surface, int(center[0] - width / 2),
                      int(center[1] - size), text, size, color)

    def words(self, surface, text, box, size=22, color=WHITE) -> None:
        """Words in a box, in as many lines as they need."""
        box = pygame.Rect(box)
        for i, line in enumerate(self.wrap(text, size, box.w)):
            if (i + 1) * (size + 6) > box.h:
                break
            image = self.font(size).render(line, True, color)
            surface.blit(image, (box.x, box.y + i * (size + 6)))
