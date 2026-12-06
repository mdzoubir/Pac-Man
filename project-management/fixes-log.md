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

---

## Fix 5: packaging spec no longer copies the config twice

**Date:** 2026-11-24
**Owner:** Ayman
**File:** `pacman.spec`

### Problem

`pacman.spec` put `config.json` and `PLAYING.txt` in two places: inside
`_internal/` (through `datas`) and next to the executable (through the
`shutil.copy2` lines at the end). The game never reads the copies in
`_internal/`, because the config path is the command-line argument. Two copies
of the config is confusing: a player could edit the wrong one.

### What changed

Removed the two `datas` lines for `config.json` and `PLAYING.txt`. Only the
sprites and the font licence are still in `datas`. The copies next to the
executable did not change. No code changed.

### Checked

- `make build` on macOS works. `dist/PacMan42/` holds `PacMan42`,
  `_internal/`, `config.json` and `PLAYING.txt`. `_internal/` has no
  `config.json` or `PLAYING.txt` anymore.
- The built game was copied outside the repo and started with
  `./PacMan42 config.json`: it runs with no error. So the sprites load inside
  the build: `SPRITES_DIR` (`Path(__file__)` in `src/constants.py`) needs no
  change, because in PyInstaller 6 `__file__` points inside `_internal/`.
- `mazegenerator` is in the build (no PyInstaller warning about it).
- This is a macOS build. PyInstaller does not cross-compile, so the Linux
  build still has to be made with `make build` on a school machine.

---

## Fix 6: `game.py` split into small methods

**Date:** 2026-11-26
**Owner:** arochd
**File:** `src/game.py`

### Problem

`run()` held the whole game in one long loop: key handling for every
screen, the gameplay update and the drawing, about 200 lines. It was hard
to read and hard to explain at the defense.

### What changed

The code from commit `fd7090b` ("making the game file readable", reverted in
`b8c837f`) is back, with the full `Args:` / `Returns:` docstrings that
`bd11dbc` added, so every parameter is still documented (subject III.1).

- `run()` is now 4 steps per frame: `_handle_input()`, `_update(dt)`,
  `_draw(hud)`, `show_frame()`.
- `_handle_input()` sends each key to the method of the current screen:
  `_menu_keys`, `_playing_keys`, `_paused_keys`, `_level_done_keys`,
  `_end_screen_keys`.
- Repeated code became helpers: `start_new_game()` (reset and start
  level 1), `_enter_end_screen(state)` (reset the name entry),
  `_save_score()`, `_draw_level_done()`.

The game behaves exactly the same. `level.py` (mzoubir's) was not touched.

### Checked

- The code, docstrings aside, is identical to `fd7090b` (compared with
  Python's `ast` module).
- `make lint`: flake8 and mypy clean (21 files).
- Headless playthrough with scripted keys: menu, instructions,
  highscores, play, pause, cheat C, K through all 10 levels, victory
  screen. Same results as before the change.

## Delivery review: width, assets and management evidence

Date: 2026-12-04. Requested by arochd; current working-tree changes, commit pending.

- Config clamps width to14..50 separately from height10..50; maze adapter rejects
  invalid direct dimensions. Minimum real-generator pattern regression added.
- Removed359 unused art/metadata files, preserving dynamic paths, both supported
  font shades and all directional ghost/player states; restored required license.
- Fixed root pacman.spec references after earlier removal of PLAYING.txt/fonts.
- Added an executable acceptance suite and consolidated dated management evidence.
- Tests use temporary scores/configs; the user's local test config is preserved.

Current results are in acceptance-test-plan.md. No deployment or independent
manual sign-off is implied by this entry.
