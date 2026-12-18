"""Persistent top-10 highscore table, loaded and saved as JSON."""
import os
import json


class HighscoreTable:
    """A top-10 list of (name, score), saved to and loaded from a file."""

    def is_valid_name(self, name: str) -> bool:
        """Say whether a player name is allowed.

        A name is valid when it is 1 to 10 characters of letters, digits or
        spaces after trimming leading and trailing whitespace.

        Args:
            name: The name to check.

        Returns:
            True if the name is valid, False otherwise.
        """
        name = name.strip()
        length = len(name)
        if not (length >= 1 and length <= 10) or name.isspace():
            return False
        allowed = (
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "abcdefghijklmnopqrstuvwxyz0123456789 "
        )
        for char in name:
            if char not in allowed:
                return False
        return True

    def __init__(self, file_path: str) -> None:
        """Remember where the highscores are stored.

        Args:
            file_path: Path of the JSON highscore file.
        """
        self.file_path = file_path
        self._entries: list[tuple[str, int]] = []

    def load(self) -> None:
        """Load the highscores, ignoring a missing or broken file.

        Bad or missing data leaves the table empty instead of raising, so
        the game still starts.
        """
        self._entries = []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except (OSError, ValueError) as error:
            print(f"Cannot load highscores: {error}")
            return

        if not isinstance(data, list):
            print("Highscore data must be a list")
            return

        for entry in data:
            if not isinstance(entry, list) or len(entry) != 2:
                continue

            name, score = entry

            if not isinstance(name, str):
                continue
            name = name.strip()
            if not self.is_valid_name(name):
                continue
            if type(score) is not int or score < 0:
                continue

            self._entries.append((name, score))

        self._entries.sort(key=lambda entry: entry[1], reverse=True)
        self._entries = self._entries[:10]

    def add(self, name: str, score: int) -> None:
        """Add one score and keep only the top 10.

        Args:
            name: The player name (must be valid).
            score: The score (a non-negative integer).

        Raises:
            ValueError: If the name or score is invalid.
        """
        name = name.strip()
        if not self.is_valid_name(name):
            raise ValueError("Invalid player name")
        if type(score) is not int or score < 0:
            raise ValueError("Score must be non-negative integer")
        if os.path.exists(self.file_path) and not os.access(
                          self.file_path, os.W_OK):
            raise ValueError("Cannot save highscores: Access error")

        previous = self._entries.copy()

        self._entries.append((name, score))
        self._entries.sort(key=lambda entry: entry[1], reverse=True)
        self._entries = self._entries[:10]
        try:
            self.save()
        except ValueError:
            self._entries = previous
            raise

    def save(self) -> None:
        """Write the highscores to the file as JSON.

        Raises:
            ValueError: If the file cannot be written.
        """
        try:
            with open(self.file_path, 'w', encoding="utf-8") as f:
                json.dump(self._entries, f, indent=4)
        except (OSError, ValueError) as err:
            raise ValueError(f"Cannot save highscores: {err}")

    def entries(self) -> list[tuple[str, int]]:
        """Return a copy of the top-10 (name, score) list.

        Returns:
            The entries, best score first.
        """
        return self._entries.copy()
