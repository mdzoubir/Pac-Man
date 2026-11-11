import json



# TODO: Write to a temporary file, then replace the original.
# TODO: Restore entries if saving fails so retries don't add duplicates.


def is_valid_name(name: str) -> bool:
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


class HighscoreTable:
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path
        self._entries: list[tuple[str, int]] = []


    def load(self) -> None:
        self._entries = []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
            print(f"Cannot load highscores: {error}")
            return

        if not isinstance(data, list):
            print("Highscore data must be a list")
            return

        for entry in data:
            if not isinstance(entry, list) or len(entry) != 2:
                continue

            name, score = entry

            if not isinstance(name, str) or not is_valid_name(name):
                continue
            if type(score) is not int or score < 0:
                continue

            self._entries.append((name, score))

        self._entries.sort(key=lambda entry: entry[1], reverse=True)
        self._entries = self._entries[:10]


    def add(self, name: str, score: int) -> None:
        if not is_valid_name(name):
            raise ValueError("Invalid player name")
        if type(score) is not int or score < 0:
            raise ValueError("Score must be non-negative integer")
        self._entries.append((name, score))
        self._entries.sort(key=lambda entry: entry[1], reverse=True)
        self._entries = self._entries[:10]

    def save(self) -> None:
        try:
            with open(self.file_path, 'w', encoding="utf-8") as f:
                json.dump(self._entries, f, indent=4)
        except OSError as err:
            raise ValueError(f"Cannot save highscores: {err}") from err

    def entries(self) -> list[tuple[str, int]]:
        return self._entries.copy()



if __name__ == "__main__":
    table = HighscoreTable("test_scores.json")

    table.add("AIMAN", 500)
    table.add("ZOUBIR", 900)
    table.add("PLAYER", 200)
    print("Sorted:", table.entries())

    table.save()

    loaded = HighscoreTable("test_scores.json")
    loaded.load()
    print("Loaded:", loaded.entries())

    assert loaded.entries() == table.entries()

    for number in range(15):
        table.add(f"P{number}", number * 100)

    assert len(table.entries()) == 10
    print("Top 10:", table.entries())

    try:
        table.add("AIMAN", -1)
    except ValueError as error:
        print("Expected error:", error)
