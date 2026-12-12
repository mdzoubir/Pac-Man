"""Window and drawing primitives for the game.

This is the only module allowed to use pygame. Every function here has an
equivalent in MiniLibX (see project-management/analysis-and-choices.md).
All the other modules work with numbers and grid positions only.
"""

import sys
import time
import pygame

from typing import Dict, List, Optional, Tuple
from string import ascii_lowercase, digits

from src.constants import (
    BACKGROUND_COLOR, Color, WALL_COLOR,
    SPRITES_DIR
)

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


class Renderer:
    """Owns the game window and draws on it."""

    def __init__(self, width: int = 1800, height: int = 1200) -> None:
        """Open the game window and start the frame timer.

        Args:
            width: Window width in pixels.
            height: Window height in pixels.
        """
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Pac-Man")

        self.last_time = time.perf_counter()

        self.rectangles: Dict[Tuple[int, int, Color], pygame.Surface] = {}
        self.images: Dict[
            Tuple[str, Optional[int], Optional[int]], pygame.Surface
        ] = {}
        self._glyph_sizes: Dict[str, Tuple[int, int]] = {}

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

        The timing uses the system clock and a sleep, not a pygame clock,
        so it maps directly to C (clock_gettime + usleep) for MiniLibX.

        Args:
            fps: Maximum number of frames per second.

        Returns:
            Seconds since the previous frame, at most 0.05.
        """
        pygame.display.flip()
        target = 1.0 / fps
        elapsed = time.perf_counter() - self.last_time
        if elapsed < target:
            time.sleep(target - elapsed)
        now = time.perf_counter()
        dt = now - self.last_time
        self.last_time = now
        return min(dt, 0.05)

    def _make_solid(self, width: int, height: int, color: Color
                    ) -> pygame.Surface:
        """Build a one-colour image by writing pixels.

        Same as mlx_new_image + writing each pixel through the buffer
        from mlx_get_data_addr, since MiniLibX has no fill function.

        Args:
            width: Image width in pixels.
            height: Image height in pixels.
            color: Fill colour as (red, green, blue).

        Returns:
            The finished image.
        """
        surface = pygame.Surface((width, height))
        for y in range(height):
            for x in range(width):
                surface.set_at((x, y), color)
        return surface

    def clear_screen(self, color: Color = BACKGROUND_COLOR) -> None:
        """Fill the whole screen with a single colour.

        Args:
            color: Fill colour as (red, green, blue).
        """
        self.draw_rectangle(0, 0, self.width, self.height, color)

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
            self.rectangles[key] = self._make_solid(width, height, color)
        self.screen.blit(self.rectangles[key], (x, y))

    def load_image(
        self,
        filename: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
    ) -> pygame.Surface:
        """Load a sprite at its native size or resized to width x height.

        Args:
            filename: Sprite file name, with its extension, under
                SPRITES_DIR (for example "pacman_2.png").
            width: Target width in pixels, or None for native size.
            height: Target height in pixels (defaults to width when width
                is given).

        Returns:
            The loaded (and optionally resized) image. Exits with a
            message if the file cannot be loaded.
        """
        target_h = width if height is None else height
        key = (filename, width, target_h)
        if key in self.images:
            return self.images[key]

        path = SPRITES_DIR / filename
        try:
            source = pygame.image.load(str(path))
        except Exception as e:
            print(f"Cannot load sprite {path}: {e}", file=sys.stderr)
            sys.exit(1)

        src_w, src_h = source.get_size()
        if width is None or target_h is None or (src_w, src_h) == (
            width, target_h
        ):
            self.images[key] = source
            return source

        scaled = pygame.Surface((width, target_h), pygame.SRCALPHA)
        for y in range(target_h):
            for x in range(width):
                color = source.get_at(
                    (x * src_w // width, y * src_h // target_h))
                scaled.set_at((x, y), color)
        self.images[key] = scaled
        return scaled

    def draw_image(
        self,
        name: str,
        x: int,
        y: int,
        width: Optional[int] = None,
        height: Optional[int] = None,
        centered: bool = False,
    ) -> None:
        """Draw an image at native or scaled size, aligned by corner or centre.

        Args:
            name: Image file name, with extension, under SPRITES_DIR.
            x: Left edge, or centre X if centered is True, in pixels.
            y: Top edge, or centre Y if centered is True, in pixels.
            width: Width to draw, in pixels. None uses the file's width.
            height: Height to draw, in pixels. Defaults to width when
                width is given, or the file's height when width is None.
            centered: If True, treat (x, y) as the centre instead of the
                top left corner.
        """
        image = self.load_image(name, width, height)
        if centered:
            w, h = image.get_size()
            x -= w // 2
            y -= h // 2
        self.screen.blit(image, (x, y))

    def draw_sprite_text(
            self, text: str, x: int, y: int,
            scale: int = 1, shade: str = "dark"
    ) -> None:
        """Draw text from the bitmap-font glyph images, left to right.

        Each character is drawn as its own image, so no font engine is
        used. Unknown characters are skipped.

        Args:
            text: The text to draw (letters, digits and a few symbols).
            x: Left edge of the first glyph, in pixels.
            y: Top edge, in pixels.
            scale: How many times to enlarge each glyph.
            shade: "light" or "dark" glyph set.
        """
        lookup = {':': 'colon', '/': 'slash', '!': 'exclamation', '-': 'dash'}

        if scale <= 0 or shade not in ('dark', 'light'):
            return

        cursor_x = x
        for char in text.upper():
            if char == " ":
                cursor_x += 4 * scale
                continue
            if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
                filename = f"ui/font/regular/{shade}/{char}.png"
            else:
                symbol = lookup.get(char, None)
                if symbol is None:
                    continue
                filename = f"ui/font/regular/{shade}/{symbol}.png"

            size = self._glyph_size(filename)
            if size is None:
                continue
            width, height = size
            self.draw_image(
                filename, cursor_x, y, width * scale, height * scale)
            cursor_x += width * scale

    def _glyph_size(self, filename: str) -> Optional[Tuple[int, int]]:
        """Give a glyph image's native (width, height), loaded once.

        The size is read from disk the first time and then cached, so the
        text is not re-loaded every frame. A missing glyph returns None
        and is skipped instead of crashing.

        Args:
            filename: The glyph image path under SPRITES_DIR.

        Returns:
            The (width, height) in pixels, or None if it cannot load.
        """
        if filename not in self._glyph_sizes:
            try:
                image = pygame.image.load(str(SPRITES_DIR / filename))
            except Exception:
                return None
            self._glyph_sizes[filename] = image.get_size()
        return self._glyph_sizes[filename]
