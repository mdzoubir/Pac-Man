"""Window and drawing primitives for the game.

This is the only module allowed to use pygame. Every function here has an
equivalent in MiniLibX (see the table in the README). All the other modules
work with numbers and grid positions only.
"""

import pygame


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

    def process_events(self) -> bool:
        """Read the events received during this frame.

        Returns:
            False if the player closed the window, True otherwise.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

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

    def clear_screen(self, color: tuple[int, int, int] = (0, 0, 0)) -> None:
        """Fill the whole screen with a single colour.

        Args:
            color: Fill colour as (red, green, blue).
        """
        self.screen.fill(color)

    def draw_rectangle(
        self, x: int, y: int, width: int,
        height: int, color: tuple[int, int, int] = (0, 0, 255)
    ) -> None:
        """Draw a filled rectangle.

        Args:
            x: Left edge, in pixels.
            y: Top edge, in pixels.
            width: Rectangle width in pixels.
            height: Rectangle height in pixels.
            color: Fill colour as (red, green, blue).
        """
        surface = pygame.Surface((width, height))
        surface.fill(color)
        self.screen.blit(surface, (x, y))

    def draw_circle(
        self, center_x: int, center_y: int,
        radius: int, color: tuple[int, int, int] = (255, 0, 0)
    ) -> None:
        """Draw a filled circle, pixel by pixel.

        The pixel loop is the MiniLibX way of drawing a shape, since
        MiniLibX only offers mlx_pixel_put.

        Args:
            center_x: Centre of the circle, horizontal position.
            center_y: Centre of the circle, vertical position.
            radius: Radius in pixels.
            color: Fill colour as (red, green, blue).
        """
        for x in range(center_x - radius, center_x + radius + 1):
            for y in range(center_y - radius, center_y + radius + 1):
                if (x - center_x) ** 2 + (y - center_y) ** 2 <= radius**2:
                    self.screen.set_at((x, y), color)

    def draw_text(
        self, text: str, x: int, y: int,
        color: tuple[int, int, int] = (255, 255, 255)
    ) -> None:
        """Draw a line of text.

        Args:
            text: The text to display.
            x: Left edge of the text, in pixels.
            y: Top edge of the text, in pixels.
            color: Text colour as (red, green, blue).
        """
        self.screen.blit(self.font.render(text, True, color), (x, y))
