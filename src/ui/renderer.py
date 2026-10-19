"""Window and drawing primitives for the game.

This is the only module allowed to use pygame. Every function here has an
equivalent in MiniLibX (see project-management/analysis-and-choices.md).
All the other modules work with numbers and grid positions only.
"""

from typing import Dict, List, Tuple

import pygame

from src.constants import (
    BACKGROUND_COLOR, Color, PLAYER_COLOR, TEXT_COLOR, WALL_COLOR
)

# pygame key -> name used by the rest of the game.
# Arrows and WASD give the same name.
KEY_NAMES: Dict[int, str] = {
    pygame.K_UP: "up",
    pygame.K_DOWN: "down",
    pygame.K_LEFT: "left",
    pygame.K_RIGHT: "right",
    pygame.K_RETURN: "enter",
    pygame.K_ESCAPE: "escape",
    pygame.K_p: "pause",
}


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
        self.circles: Dict[Tuple[int, Color], pygame.Surface] = {}
        self.rectangles: Dict[Tuple[int, int, Color], pygame.Surface] = {}
        self.images: Dict[str, pygame.Surface] = {}

    def get_keys(self) -> List[str]:
        """Read the keys pressed during this frame.

        Returns:
            The names of the keys pressed ("up", "down", "left",
            "right", "enter", "escape", "p"), and "quit" if the window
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

    def show_frame(self, fps: int = 60) -> None:
        """Display the finished frame and wait to keep a steady speed.

        Args:
            fps: Maximum number of frames per second.
        """
        pygame.display.flip()
        self.clock.tick(fps)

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

    def draw_circle(
        self, center_x: int, center_y: int,
        radius: int, color: Color = PLAYER_COLOR
    ) -> None:
        """Draw a filled circle.

        The first time a circle of this size and colour is needed, it is
        drawn pixel by pixel into an image (mlx_pixel_put into an
        mlx_new_image). After that, the same image is just put on the
        screen (mlx_put_image_to_window).

        Args:
            center_x: Centre of the circle, horizontal position.
            center_y: Centre of the circle, vertical position.
            radius: Radius in pixels.
            color: Fill colour as (red, green, blue).
        """
        key = (radius, color)
        if key not in self.circles:
            size = 2 * radius + 1
            surface = pygame.Surface((size, size), pygame.SRCALPHA)
            for x in range(size):
                for y in range(size):
                    if (x - radius) ** 2 + (y - radius) ** 2 <= radius ** 2:
                        surface.set_at((x, y), color)
            self.circles[key] = surface
        self.screen.blit(
            self.circles[key], (center_x - radius, center_y - radius)
        )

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
    
    def draw_image(self, path: str, x: int, y: int) -> None:
        if path not in self.images:
            self.images[path] = pygame.image.load(path).convert_alpha()

        self.screen.blit(self.images[path], (x, y))
