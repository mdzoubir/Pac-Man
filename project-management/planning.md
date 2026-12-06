# Pac-Man — Project Plan

> Historical baseline: written for the original October target. Ayman means
> arochd (`arochd`); Simo refers to teammate mzoubir (`mzoubir`). The original
> proposed BFS/cheat scope is retained as planning evidence, not a statement of
> current implementation. See README.md, gantt.md and analysis-and-choices.md in
> this directory for actual decisions, progress and pending release work.

**Team:** Ayman and Simo.
**Start:** 2026-09-20. **Plan written:** 2026-09-25.
**Target end:** 2026-10-25 (change the dates below if our deadline is different).

---

## 1. How we split the work

Each of us owns a **whole feature**: the logic, the algorithm **and** the drawing.

- **Simo = inside the maze.** Everything that happens while a level is played:
  the map, Pac-Man, the ghosts, the dots, and how they are drawn.
- **Ayman = around the maze.** Everything that builds and wraps the levels:
  config, maze generation, the game flow between screens, menus, highscores,
  cheats, packaging.

Why this split stops the waiting:

- Simo's code needs **nothing** from Ayman. For the config values he uses a
  plain dict until the real `Config` is plugged in.
- Ayman's code calls Simo's code through a **few fixed functions** (section 3).
  Until they are finished, they are stubs that return fake values, so Ayman is
  never blocked either.

### Simo — inside the maze

| File | Logic / algorithm | Drawing |
|---|---|---|
| `src/grid.py` ✅ | Walls of each cell, neighbours | — |
| `src/ui/renderer.py` ✅ | Window, key reading | Rectangles, circles, text (the only pygame file) |
| `src/ui/maze_view.py` | Cell → pixel conversion | Walls, the "42" cells, pacgums, super-pacgums |
| `src/level.py` | Place everything: player in the centre, ghosts and super-pacgums in the corners, pacgums in the open cells. Eating, points, super-pacgum timer, collisions, life lost, respawn | Draws the level (calls maze_view and the entities) |
| `src/entities/entity.py` | Base class: cell, direction, speed, one step | — |
| `src/entities/player.py` | Movement with a **buffered turn** (press a direction before the junction, it turns when possible) | Pac-Man with an opening mouth, facing where it goes |
| `src/entities/ghost.py` | **BFS** chase with 4 different targets, flee when edible, go home when eaten, respawn delay | Ghost body and eyes, blue when edible, blinking at the end, eyes only when eaten |
| `src/ui/hud.py` | — | Score, lives, level, time left |
| `tests/` | Tests for grid, level, ghost | — |

### Ayman — around the maze

| File | Logic / algorithm | Drawing |
|---|---|---|
| `src/config_loader.py` ✅ (to finish) | Parse JSON with comments, validate, **clamp** | — |
| `src/maze.py` | Call the other group's package, `PERFECT=False`, catch its errors, build a `Grid` | — |
| `src/game.py` | **State machine** (menu → playing ⇄ paused → level done → game over / victory → name → menu), main loop, level timer, 10 levels, score and lives kept between levels | — |
| `src/highscore.py` | Load / save safely, top 10 sorted, name validation | — |
| `src/ui/menu.py` | Menu navigation with the keys | Main menu, highscores, instructions |
| `src/ui/screens.py` | Name typing (max 10, letters, digits, spaces) | Pause, game over, victory, name entry |
| `src/cheat.py` | Cheat keys: invincible, skip level, freeze ghosts, +1 life, speed, eat all | "CHEAT ON" label |
| `pacman.spec`, itch.io | PyInstaller build, upload | — |
| `Makefile`, `requirements.txt`, `config.json` | — | — |

### Both

| File | Rule |
|---|---|
| `src/constants.py` | Colours, key names, game states. Talk before changing. |
| `README.md` | Each writes the sections of his part (see week 4). |
| `project-management/` | Written together, updated every week. |

---

## 2. Where our code meets

```
AYMAN                                   SIMO
-----                                   ----
config_loader.py ──── config values ──► level.py (reads them as a dict)
maze.py ─────────── makes a Grid ─────► grid.py
game.py ─────────── creates / updates ► level.py
game.py ─────────── calls ────────────► hud.py
menu.py, screens.py ── draw with ─────► renderer.py
cheat.py ────────── sets flags on ────► level.py
```

Arrows only go **from Ayman to Simo**. Simo never waits for Ayman.
Ayman only needs the functions below to exist — stubs are enough.

---

## 3. The contracts (Day 1, together, ~1 hour)

We write these signatures **together**, commit them as stubs (fake return
values), and **never change them without telling the other**.

### Config keys (Ayman gives, Simo reads)

| Key | Type | Default | Range |
|---|---|---|---|
| `highscore_filename` | str | `"highscores.json"` | — |
| `levels` | list of `{"width": int, "height": int}` | 10 levels of 15×15 | at least 10, sizes 10–50 |
| `lives` | int | 3 | 1–10 |
| `level_max_time` | int (seconds) | 90 | 10–600 |
| `seed` | int | 42 | ≥ 0 |
| `pacgum` | int (max number of pacgums) | 42 | 1–2500 |
| `points_per_pacgum` | int | 10 | 1–10000 |
| `points_per_super_pacgum` | int | 50 | 1–10000 |
| `points_per_ghost` | int | 200 | 1–10000 |
| `super_pacgum_duration` | int (seconds) | 7 | 1–30 |
| `ghost_respawn_delay` | int (seconds) | 5 | 1–30 |

### Simo's functions that Ayman calls

```python
# src/ui/renderer.py
class Renderer:
    def get_keys(self) -> List[str]: ...
        # keys pressed this frame, as names: "up", "down", "left", "right",
        # "enter", "escape", "p", "backspace", "f1".."f6", letters, digits,
        # "space", and "quit" when the window is closed
    def clear_screen(self, color) -> None: ...
    def draw_rectangle(self, x, y, width, height, color) -> None: ...
    def draw_circle(self, x, y, radius, color) -> None: ...
    def draw_text(self, text, x, y, color) -> None: ...
    def show_frame(self) -> None: ...

# src/level.py
class Level:
    def __init__(self, grid: Grid, config: Dict[str, Any]) -> None: ...
    def set_direction(self, direction: int) -> None: ...  # NORTH, EAST...
    def update(self, dt: float) -> int: ...  # points won in this frame
    def draw(self, renderer: Renderer) -> None: ...
    def is_cleared(self) -> bool: ...        # no pacgum left
    def player_caught(self) -> bool: ...     # True once, when a life is lost
    def eat_all(self) -> None: ...           # cheat: skip level
    invincible: bool                         # cheat flags
    ghosts_frozen: bool
    speed_boost: bool

# src/ui/hud.py
def draw_hud(renderer: Renderer, score: int, lives: int,
             level: int, time_left: float) -> None: ...
```

### Ayman's functions

```python
# src/maze.py
class MazeError(Exception): ...
def generate_maze(width: int, height: int, seed: Optional[int]) -> Grid: ...

# src/highscore.py
class HighscoreTable:
    def __init__(self, path: str) -> None: ...
    def load(self) -> None: ...
    def save(self) -> None: ...
    def add(self, name: str, score: int) -> None: ...
    def entries(self) -> List[Tuple[str, int]]: ...
def is_valid_name(name: str) -> bool: ...

# src/game.py
class Game:
    def __init__(self, config: Config, renderer: Renderer) -> None: ...
    def run(self) -> None: ...
```

**Who owns score and lives?** `game.py` (Ayman). `Level.update()` only
returns the points won, and `player_caught()` says when to remove a life.
That is why a level never needs to know the total score.

---

## 4. How we work without waiting

1. **Fake data.** `tests/fake_maze.py` holds a small hand-made maze
   (`FAKE_MAZE`) and a `FAKE_CONFIG` dict with the defaults above. Anyone who
   needs a maze or a config before the real one is ready uses these.
2. **One try-script each**, to run only your own part:
   - Simo: `tests/try_level.py` — opens a window, plays a level on `FAKE_MAZE`.
   - Ayman: `tests/try_config.py` — loads good and broken configs and prints
     the result. Later `pac-man.py` itself, with the stub `Level`.
3. **Stubs first.** A function in the contract exists from Day 1, even if it
   returns a fake value. When the real one is ready, the caller changes
   nothing.
4. **Git.**
   - One branch per task: `feat/ghost-ai`, `feat/highscore`…
   - `git pull` from `dev` every morning.
   - Merge to `dev` every 1–2 days, in small pieces.
   - The other one reads the pull request before it is merged.
   - Nobody pushes to `main` alone.
5. **`make lint` before every commit.** Never let flake8 / mypy errors pile up.
6. **Short check-in every day** (10 min): what I did, what I do next, what
   blocks me. A blocker goes in `risks.md` the same day.

---

## 5. Week by week

### Day 1 — together (2026-09-25 / 26)

- [ ] Commit the current cleanup (new grid, deleted files) on `dev`
- [x] Add `pygame-ce` to `requirements.txt` (plain pygame has no build for Python 3.14), `make install`
- [ ] Write `src/constants.py` (colours, game states)
- [x] `tests/fake_maze.py`
- [ ] Write all the stubs of section 3
- [ ] Agree the config keys (section 3) and put them in `config.json`
- [ ] **Get the A-Maze-ing package** from the other group — biggest risk

### Week 1 (09-26 → 10-02) — a maze you can play in

| Simo | Ayman |
|---|---|
| `renderer.py`: use `pygame.draw.rect` / `circle`, add `get_keys()` | `config_loader.py`: clamp instead of default, `levels` list (fill up to 10), new keys, missing / not-JSON file → clear error and exit |
| `maze_view.py`: draw walls, "42" cells, pacgums, super-pacgums | `maze.py`: call the package, catch errors, check the result, build a `Grid` (use `FAKE_MAZE` until the package arrives) |
| `level.py`: place player, ghosts, pacgums, super-pacgums | `game.py`: state machine skeleton: MENU → PLAYING ⇄ PAUSED, main loop with `dt` |
| `player.py`: buffered movement, eating, points | `menu.py`: draw the main menu, move with ↑ ↓, Enter to choose |

**End of week, together:** start from the menu, play a level, Pac-Man moves and
eats. Merge to `dev`.

### Week 2 (10-03 → 10-09) — a full game

| Simo | Ayman |
|---|---|
| `ghost.py`: BFS chase with 4 different targets | `game.py`: 10 levels (level 1 = config seed, others random), timer, what happens when time is up, score and lives kept between levels |
| Edible mode after a super-pacgum: flee, blink at the end | `highscore.py`: missing / broken file safe, top 10, names checked |
| Eaten ghost: points, go home, respawn after the delay | `screens.py`: pause, game over, victory, name typing |
| Collisions: life lost, respawn in the centre, short invincibility | `menu.py`: highscores screen, instructions screen |

**End of week, together:** a full game, menu → levels → game over or victory →
name → highscores → menu, without touching the terminal.

### Week 3 (10-10 → 10-16) — cheats, polish, no crash

| Simo | Ayman |
|---|---|
| `hud.py`: score, lives, level, time | `cheat.py`: all cheat keys + "CHEAT ON" label + keys listed on the instructions screen |
| Pac-Man mouth animation, ghost looks | `pacman.spec`: first PyInstaller build, **test an itch.io upload now**, not in the last week |
| Edge cases: player and ghost swap cells in one frame, dying on the last pacgum, eating 2 ghosts at once | `tests/configs/`: ~15 broken configs (empty, `{}`, garbage, negative lives, huge sizes, wrong types, unknown keys, `#` inside strings…) |
| Unit tests: grid, level, ghost | Speed / difficulty tuning together with Simo |

**End of week, together:** one hour trying to break the game. Zero tracebacks.
`make lint` clean. Merge to `main`, tag `v0.1`.

### Week 4 (10-17 → 10-23) — documents and the swap

| Simo | Ayman |
|---|---|
| `acceptance-test-plan.md` (feature → how tested → result → bugs fixed) | Final itch.io build (unlisted), instructions inside the package |
| README: Implementation, General Software Architecture | README: first line, Description, Instructions, Configuration, Highscore, Maze Generation |
| **Swap:** add a small feature in Ayman's code | **Swap:** add a small feature in Simo's code |

**Together:** `gantt.md`, `progress-log.md` (planned vs real), `risks.md`,
blocking points, README Resources (with how we used AI) and Project Management.

### Last days (10-24 → 10-25) — mock defense

- [ ] Fresh clone, fresh venv, `make install`, reinstall the A-Maze-ing package
- [ ] `make lint` clean
- [ ] Each writes a broken config for the other and runs the game with it
- [ ] Recode drills, 10 min each: change a score via config, add a config key,
      store the level in the highscores, make ghosts move randomly…
- [ ] Each explains the other's part: Simo explains config and game flow,
      Ayman explains the ghost BFS and player movement
- [ ] Submit

---

## 6. Requirements checklist

Tick before submitting.

**General**
- [ ] Python 3.10+, flake8 clean, mypy clean with the subject's flags
- [ ] Type hints and a docstring on every function and class
- [ ] try/except everywhere it can fail, `with` for every file, no traceback ever
- [ ] Makefile: install, run, debug, clean, lint (+ lint-strict)
- [ ] `.gitignore`

**Config and start**
- [ ] `python3 pac-man.py config.json`, exactly one argument
- [ ] `#` comment lines ignored
- [ ] Bad value → clamped + message; missing key → default + message; unknown key → ignored

**Maze**
- [ ] The other group's package, not modified, `PERFECT=False`
- [ ] Generator error handled
- [ ] Level 1 fixed seed, next levels random

**Game**
- [ ] Pacgums in most corridors, super-pacgums in the 4 corners
- [ ] 4 ghosts, one per corner; player starts in the centre
- [ ] Arrows and WASD, walls block
- [ ] 3 lives, life lost on ghost, respawn in the centre, game over at 0
- [ ] Super-pacgum → ghosts edible for a while, they flee
- [ ] Eaten ghost goes back to its corner after a delay
- [ ] Score +X / +Y / +Z, never goes down
- [ ] At least 10 levels, time limit per level, score and lives kept
- [ ] Pause and resume
- [ ] Cheat mode that really helps the reviewer

**Screens**
- [ ] Main menu: Start, Highscores, Instructions, Exit
- [ ] HUD: score, lives, level, time left
- [ ] Pause menu: Resume, Main menu
- [ ] Game over and victory: final score, name entry, back to menu

**Highscores**
- [ ] Saved on disk, safe if the file is missing or broken
- [ ] Top 10, names max 10 chars (letters, digits, spaces), scores ≥ 0
- [ ] Loaded at start, saved at the end, shown in the menu

**Packaging**
- [ ] Unlisted free build on itch.io, works, instructions inside
- [ ] `pacman.spec` at the repo root, can be rebuilt during review

**README** — first line in italics, Description, Instructions, Resources (+ AI
use), Configuration, Highscore (+ why), Maze Generation, Implementation,
General Software Architecture, Project Management. In English.

**Project management** — timeline, progress vs plan, analysis and choices,
risks, team organization, acceptance test plan, blocking points.

---

## 7. Main risks

| Risk | What we do |
|---|---|
| A-Maze-ing package late or hard to use | Ask on Day 1. Everything uses `FAKE_MAZE` until it arrives; only `maze.py` changes when it does. |
| One of us is away for some days | Stubs + reading each other's pull requests, so the other can continue. |
| The package is reinstalled at the defense and breaks our code | Never modify it; test a fresh reinstall in the last days. |
| Lint errors pile up | `make lint` before every commit. |
| The itch.io build fails at the end | First build in week 3, not week 4. |
| The config is changed at the defense and crashes the game | The broken-config tests of week 3. |
| Too many extras | No extra feature before everything in section 6 is ticked. |
