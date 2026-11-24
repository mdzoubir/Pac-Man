"""Cheat mode: invincibility and level skipping, toggled with keys."""


class CheatMode:
    """Toggle invincibility, frozen time and access to level skipping."""

    def __init__(self) -> None:
        """Start each game with cheat mode disabled."""
        self.enabled = False

    def handle_key(self, key: str) -> bool:
        """Toggle with C; request a skip with K only while enabled.

        Args:
            key: The name of the key pressed.

        Returns:
            True if a level skip is requested (K while cheats are on).
        """
        if key == "c":
            self.enabled = not self.enabled
        return key == "k" and self.enabled
