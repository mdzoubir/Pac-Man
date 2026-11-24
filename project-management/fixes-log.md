# Fixes log

The fixes made after the project review of 2026-11-24, one entry per change.
Each entry says which problem it solves, which files changed, and how it was
checked.

---

## Fix 1: config loader reads the `levels` list

**Date:** 2026-11-24
**Owner:** Ayman
**File:** `src/config_loader.py`

### Problem

- `config.json` (and the plan) use the key `"levels"`, but the loader looked
  for `"level"` and for `width` / `height` at the top level. The 10 level sizes
  were lost, and every run printed 3 "missing" warnings.
- The level sizes were never checked. A bad size in the config (for example
  `{"width": -5}`) could crash the game. The subject says the config will be
  changed during the defense.
- Broken JSON printed a raw Python tuple:
  `Error: ('invalid JSON', JSONDecodeError(...))`. The subject asks for clear
  messages.
- The default highscore file was `highscore.json`, but `config.json` and
  `.gitignore` use `highscores.json`.
- 3 tests in `tests/test_config_loader.py` failed because of the `levels` key.

### What changed

1. Removed the top-level `width` and `height` keys and renamed `level` to
   `levels`.
2. Added `LEVEL_SIZE`, the rule for one level's width or height: 10 to 50,
   default 15.
3. At the end of `validate()`, each level's `width` and `height` are checked
   with the existing `fix_value()` function. A bad or missing size becomes 15,
   with a note. A level that is not an object becomes 15x15.
4. If there are fewer than 10 levels, a note is printed and 15x15 levels are
   added until there are 10.
5. Broken JSON now prints:
   `Error: invalid JSON in config.json: Expecting ... line 1 column 2`.
6. The default highscore file is now `highscores.json`.

### Checked

- `config.json` loads with no warnings, and the 10 sizes are kept (level 10 is
  40x35).
- `{"width": -5, "height": "big"}` gives notes and becomes 15x15.
- 2 levels are padded to 10, with a note.
- flake8 and mypy are clean on this file.
- Tests: 38 pass, 1 fails. The failing test,
  `test_comments_errors_and_unknown_keys`, expects a file containing `[]` to
  raise an error. We kept the current behaviour (a note, then defaults) because
  the subject says "log a clear message, and continue".

---

## Fix 2: the game uses the A-Maze-ing package

**Date:** 2026-11-24
**Owner:** Ayman
**Files:** `src/maze.py`, `src/game.py`

### Problem

- `src/maze.py` was empty. The game never used the assigned `mazegenerator`
  package (subject V.4).
- `game.py` played every level on the hand-made `REAL_MAZE` from
  `tests/fake_maze.py`, so the game code imported from `tests/`.
- The seed and the level sizes from the config were ignored. The rule "level 1
  uses a fixed seed, later levels are random" (VI.1) was not met.
- Victory was hardcoded to level 10 instead of using the number of levels in
  the config.

### What changed

1. `src/maze.py`: new function `generate_maze(width, height, seed)`. It calls
   `MazeGenerator(size=(width, height), perfect=False, seed=seed)` and returns
   `Grid(maze.maze)`. The package uses the same wall numbers as our `Grid`
   (1 N, 2 E, 4 S, 8 W). If the package is missing or fails, it raises a
   `ValueError` with a clear message. The import is inside the `try`, so a
   missing package gives a clean error instead of a traceback.
2. `src/game.py`: new method `new_level()`. It reads the size of the current
   level from `config["levels"]`, uses the config seed for level 1 and seed 0
   (random) for the others, and builds the `Level`.
3. `src/game.py`: Start Game and "next level" call `new_level()`. The imports
   of `Grid` and `REAL_MAZE` were removed.
4. `src/game.py`: victory comes after the last level in the config, not a fixed
   10.

The package itself is not modified (subject: use it "as-is").

### Checked

- All 10 levels are generated with the config sizes, from 15x15 up to 40x35.
- Level 1 is the same maze in every game (seed 42). Level 2 and later are
  different each time.
- The generator failing (size 0x0) gives `maze generator failed: ...`, with no
  traceback.
- mypy is clean on the whole project.

### Known

- The package prints `MazeGenerator Warning: maze is too small to add '42' in
  it` for mazes smaller than about 15x15. This is the package's own message,
  and the maze still works.
- The new victory line is 83 characters long, so flake8 reports it (E501). It
  will be fixed together with the other flake8 errors.
- `config.json` has `"pacgum": 44`, so big mazes (40x35) only get 44 dots. The
  subject says "pacgums in most corridors". A bigger value (for example 300)
  would fix this. This is a config choice, not a code change.

---

## Fix 3: the instructions screen only shows what the game does

**Date:** 2026-11-24
**Owner:** Ayman
**Files:** `design/sprites/png/ui/instructions.png` (the image the game
shows), `design/screens/02-instructions.html` (its source design)

### Problem

The "How to play" screen promised things the game does not do. A reviewer
would try them and think the game was broken:

- W A S D to move. The game only uses the arrow keys.
- ESC to pause. ESC goes back to the main menu; P pauses.
- Six cheat keys, F1 to F6. The game has two cheat keys: C turns cheat mode
  on or off (no life lost, timer stops) and K skips the level while cheat
  mode is on.

### What changed

- Controls: removed "OR W A S D". Only the arrow keys are shown.
- Pause row: now only `P`, "PAUSE / RESUME". "ESC BACK TO MENU" stays at the
  bottom of the screen.
- Cheat mode: `C` INVINCIBLE and `K` SKIP LEVEL, plus 4 lines explaining them.
  F3 to F6 were removed.
- The points, the rules box and the title did not change.

No code changed. The PNG was edited with pygame using the game's own pixel
font, because no browser was available to export the HTML again. The HTML was
updated with the same text, so the two stay the same.

### Checked

- The new image is 800x600, like before, so `game.py` draws it the same way.
- Every key on the screen matches `game.py` and `cheat.py` (C, K, P, ESC,
  ENTER, arrows).

---

## Fix 4: README explains what cheat mode does

**Date:** 2026-11-24
**Owner:** Ayman
**File:** `README.md` (Controls table)

### Problem

The Controls table said `C` toggles "cheat mode (invincibility)". It did not
say that the timer also stops while cheat mode is on (`game.py` only counts
the time down when cheat mode is off).

### What changed

`C`: "Toggle cheat mode: invincible (no life lost) and the timer stops".
The `K` row (skip level, only with cheat mode on) did not change. No code
changed.
