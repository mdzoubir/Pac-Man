"""Window and drawing primitives for the game.

This is the only module allowed to use pygame. Every function here has an
equivalent in MiniLibX (see project-management/analysis-and-choices.md).
All the other modules work with numbers and grid positions only.
"""

import sys
import pygame

from typing import Dict, List, Tuple
from string import ascii_lowercase, digits

from src.constants import (
    BACKGROUND_COLOR, Color, TEXT_COLOR, WALL_COLOR,
    SPRITES_DIR, SPRITE_SUFFIX
)

# pygame key -> name used by the rest of the game.
KEY_NAMES: Dict[int, str] = {
    pygame.K_UP: "up",
    pygame.K_DOWN: "down",
    pygame.K_LEFT: "left",
    pygame.K_RIGHT: "right",
    pygame.K_RETURN: "enter",
    pygame.K_ESCAPE: "escape",
    pygame.K_BACKSPACE: "backspace",
    pygame.K_SPACE: "space",
}

for char in digits + ascii_lowercase:
    KEY_NAMES[getattr(pygame, f"K_{char}")] = char

for number in range(1, 7):
    KEY_NAMES[getattr(pygame, f"K_F{number}")] = f"f{number}"


class Renderer:
    """Owns the game window and draws on it."""

    def __init__(self, width: int = 800, height: int = 600) -> None:
        """Open the game window and prepare the clock and the font.

        Args:
            width: Window width in pixels.
            height: Window height in pixels.
        """
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Pac-Man")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)

        # Shapes already drawn once, reused on every frame.
        self.rectangles: Dict[Tuple[int, int, Color], pygame.Surface] = {}
        self.images: Dict[Tuple[str, int], pygame.Surface] = {}

    def get_keys(self) -> List[str]:
        """Read the keys pressed during this frame.

        Returns:
            The names of the keys pressed, and "quit" if the window
            was closed. Other keys are ignored.
        """
        keys = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keys.append("quit")
            elif event.type == pygame.KEYDOWN and event.key in KEY_NAMES:
                keys.append(KEY_NAMES[event.key])
        return keys

    def close(self) -> None:
        """Close the window and release pygame.

        The program is not stopped here: the caller decides what to do
        next, so the highscores can still be saved before exiting.
        """
        pygame.quit()

    def show_frame(self, fps: int = 60) -> float:
        """Display the finished frame and wait to keep a steady speed.

        Args:
            fps: Maximum number of frames per second.

        Returns:
            Seconds since the previous frame, at most 0.05.
        """
        pygame.display.flip()
        m = self.clock.tick(fps)
        return min(m / 1000.0, 0.05)

    def clear_screen(self, color: Color = BACKGROUND_COLOR) -> None:
        """Fill the whole screen with a single colour.

        Args:
            color: Fill colour as (red, green, blue).
        """
        self.screen.fill(color)

    def draw_rectangle(
        self, x: int, y: int, width: int,
        height: int, color: Color = WALL_COLOR
    ) -> None:
        """Draw a filled rectangle.

        The rectangle is made once as an image (mlx_new_image), then
        put on the screen (mlx_put_image_to_window) every time.

        Args:
            x: Left edge, in pixels.
            y: Top edge, in pixels.
            width: Rectangle width in pixels.
            height: Rectangle height in pixels.
            color: Fill colour as (red, green, blue).
        """
        key = (width, height, color)
        if key not in self.rectangles:
            surface = pygame.Surface((width, height))
            surface.fill(color)
            self.rectangles[key] = surface
        self.screen.blit(self.rectangles[key], (x, y))

    def draw_text(
        self, text: str, x: int, y: int,
        color: Color = TEXT_COLOR
    ) -> None:
        """Draw a line of text.

        Args:
            text: The text to display.
            x: Left edge of the text, in pixels.
            y: Top edge of the text, in pixels.
            color: Text colour as (red, green, blue).
        """
        self.screen.blit(self.font.render(text, True, color), (x, y))

    def load_image(self, name: str, size: int) -> pygame.Surface:
        """Load a sprite and resize it to a square, once per size.

        Args:
            name: Sprite name without extension, e.g. "pacman_right_0".
            size: Width and height of the result, in pixels.

        Returns:
            The resized image. Exits with a message if the file cannot
            be loaded.
        """
        key = (name, size)
        if key in self.images:
            return self.images[key]

        path = SPRITES_DIR / f"{name}{SPRITE_SUFFIX}.png"
        try:
            source = pygame.image.load(str(path))
        except Exception as e:
            print(f"Cannot load sprite {path}: {e}", file=sys.stderr)
            sys.exit(1)

        src_w, src_h = source.get_size()
        scaled = pygame.Surface((size, size), pygame.SRCALPHA)
        for y in range(size):
            for x in range(size):
                color = source.get_at((x * src_w // size, y * src_h // size))
                scaled.set_at((x, y), color)
        self.images[key] = scaled
        return scaled

    def draw_image(
            self, name: str, center_x: int, center_y: int, size: int
            ) -> None:
        image = self.load_image(name, size)
        self.screen.blit(image, (center_x - size // 2, center_y - size // 2))

    def draw_ui_image(self, name: str, x: int, y: int) -> None:
        """Load and draw a UI image at its original size and top-left position."""
        path = SPRITES_DIR / name
        try:
            image = pygame.image.load(str(path)).convert_alpha()
        except (pygame.error, OSError) as e:
            raise ValueError(f"Cannot load UI image {path}: {e}") from e
        self.screen.blit(image, (x, y))
