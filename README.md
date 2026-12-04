*This project has been created as part of the 42 curriculum by mzoubir, arochd.*

# Pac-Man

A complete, playable Pac-Man game written in Python with object-oriented,
modular code and a graphical layer restricted to functions that have a
MiniLibX (MLX) equivalent.

---

## Description

This is a from-scratch re-creation of the arcade classic. The player moves
Pac-Man through a maze, eating pacgums while four ghosts chase. Eating a
super-pacgum turns the ghosts edible for a short time. The game runs through
at least ten levels of increasing size, keeps score and lives between levels,
and ends on a win (all levels cleared) or a loss (all lives gone), after which
the player enters their name for a persistent top-10 highscore table.

The whole game is driven by a single JSON configuration file and a set of
menus and screens (main menu, instructions, highscores, pause, game over,
victory).

**Key design constraint:** only `src/ui/renderer.py` is allowed to touch
`pygame`. Every call it makes maps to a MiniLibX equivalent, so the rest of
the code works purely in numbers and grid cells and could be ported to MLX by
rewriting a single module.

---

## Instructions

### Requirements
- Python 3.10 or newer
- The assigned **A-Maze-ing** package, vendored in the repo as
  `mazegenerator-2.1.0-py3-none-any.whl` (listed in `requirements.txt`)

### Install
```bash
make install          # pip install -r requirements.txt (incl. the A-Maze-ing wheel)
```

### Run
```bash
make run              # == python3 pac-man.py config.json
# or directly:
python3 pac-man.py config.json
```
The program takes **exactly one argument**: a JSON config file.

### Controls
| Key | Action |
|-----|--------|
| Arrow keys | Move Pac-Man |
| `P` | Pause / resume |
| `Esc` | Back to the main menu |
| `Enter` | Confirm a menu choice / continue |
| `C` | Toggle cheat mode: invincible (no life lost) and the timer stops |
| `K` | Skip the current level (only while cheat mode is on) |

### Developer tasks
```bash
make lint        # flake8 + mypy (project flags)
make lint-strict # flake8 + mypy --strict
make clean       # remove caches and build artefacts
make build       # package with PyInstaller (build.spec)
make test        # regression checks using temporary files and a dummy display
```

### Packaged build
A free, unlisted itch.io release is still pending. No verified download URL
is recorded yet. Build locally with `make build`; the folder contains the
executable, sprites, font license, editable config and this README.

---

## Resources

- *Pac-Man* gameplay and ghost-behaviour references (Blinky/Pinky/Inky/Clyde
  personalities), Toru Iwatani's original design notes.
- [pygame-ce documentation](https://pyga.me/docs/) for the windowing and
  blitting primitives used inside `renderer.py`.
- The assigned **A-Maze-ing** generator package (from the partner group).

### How AI was used
AI assistance (Claude Code) was used as a pair-programming and review tool on
specific, bounded tasks — never to generate the project wholesale. Concretely:
- **Design discussions**: choosing the greedy distance-based ghost chase and
  the smooth-movement interpolation approach, and weighing MLX-equivalence
  trade-offs (e.g. replacing `pygame.transform.scale` with a manual pixel loop,
  and `clock.tick` with `time.perf_counter` + `time.sleep`).
- **Debugging**: diagnosing a ghost-freeze bug (an uncleared one-shot flag) and
  a "caught before touching" collision issue (logic cells vs interpolated
  sprites).
- **Code review**: a line-by-line review pass and a two-stage review workflow
  to catch dead code and edge cases.
- **Documentation**: drafting docstrings and this README.

OpenAI Codex also assisted with selected code changes, UI refactoring,
validation, cleanup, tests and documentation in the delivery sessions.
The automated checks are recorded in the acceptance plan. Both teammates
still need to approve this disclosure and review the final implementation
for their defense; automated checks do not demonstrate personal understanding.

---

## Configuration

The game is configured with a JSON file passed on the command line. In addition
to standard JSON, **comment lines are supported**: any line whose first
non-whitespace characters are `#` or `//` is ignored.

### Keys
| Key | Type | Default | Range / notes |
|-----|------|---------|---------------|
| `levels` | list of `{width, height}` | 10 × 15×15 | padded to 10 if fewer (supports ≥ 10 levels); width clamped to 14–50, height to 10–50 |
| `lives` | int | 3 | 1–10 |
| `level_max_time` | int (seconds) | 90 | 10–600 |
| `seed` | int | 42 | ≥ 0 (used for level 1; later levels are random) |
| `pacgum` | int | 42 | 1–10000 (max pacgums placed per level; release value should be reviewed) |
| `points_per_pacgum` | int | 10 | 1–100000 |
| `points_per_super_pacgum` | int | 50 | 1–100000 |
| `points_per_ghost` | int | 200 | 1–100000 |
| `super_pacgum_duration` | int (seconds) | 7 | 1–30 |
| `ghost_respawn_delay` | int (seconds) | 5 | 1–30 |
| `highscore_filename` | str | `highscores.json` | non-empty string |

### Faulty-config handling
`src/config_loader.py` never crashes on bad input:
- **Missing key** → the documented default is used (with a `[config]` message).
- **Wrong type / empty `highscore_filename`** → the default is used.
- **Out-of-range number** → clamped into range.
- **Unknown key** → ignored (only known keys are read).
- **Non-`.json` extension / unreadable file / invalid JSON** → a clear error is
  reported and the program exits cleanly — never a Python traceback.

---

## Highscore

A persistent top-10 table (`src/highscore.py`), stored as a JSON list of
`[name, score]` pairs in the file named by `highscore_filename`.

- **Loaded** at game start and **saved** at game end.
- **Robust to file errors**: a missing or corrupt file simply starts an empty
  table instead of raising.
- **Validation**: names are 1–10 characters of letters, digits and spaces;
  scores are non-negative integers. Invalid entries in the file are skipped.
- **Top 10** only, sorted by score; the player enters their name on the game
  over / victory screen and the table is shown from the main menu.

A plain JSON file was chosen because it is human-readable, trivially portable
with the project, and needs no external database — matching the subject's
"stored as you choose" guidance while staying simple to inspect and debug.

---

## Maze Generation

Mazes are produced by the assigned external **A-Maze-ing** package, used
**as-is and unmodified**. `src/maze.py` is a thin adapter around it:

- It calls `MazeGenerator(size=(w, h), perfect=False, seed=...)` and reads the
  resulting grid of wall bitmasks (`perfect=False` gives Pac-Man-style loops,
  not a single-path maze).
- **Level 1** uses the configured `seed`; **every later level** uses a fresh
  random seed, so the first level is reproducible and the rest vary.
- The adapter **validates** the generator's output (correct dimensions, each
  cell an integer 0–15) and wraps any generator failure in an `Exception` with
  a descriptive message, so a broken or incompatible generator is reported
  cleanly instead of crashing.

Each cell is an integer whose bits are its walls: `1`=North, `2`=East,
`4`=South, `8`=West (a value of `15` is a fully-closed "42"-pattern block).

---

## Implementation

A technical summary of the core gameplay.

- **Cell model.** Every entity sits on an integer grid cell. `Entity.move` is
  timer-gated: it takes exactly one whole-cell step every `1 / speed` seconds.
  All logic — eating, collision, AI — works on whole cells, which keeps it
  simple and deterministic.
- **Smooth drawing.** To avoid a jumpy look, `Entity.render_position`
  interpolates a *float* position between the previous and current cell using
  the step timer. Only the drawing uses this; the logic stays on whole cells.
- **Collision.** A life is lost (or a ghost is eaten) when the **drawn**
  positions of the player and a ghost come within `CATCH_RADIUS` of each other,
  so a catch only registers when the sprites actually overlap, and a head-on
  "swap" through each other is caught at the crossing.
- **Ghost AI.** Each ghost targets differently (`Ghost.update_target`): Blinky
  chases directly, Pinky aims ahead of the player, and Inky and Clyde wander to
  random cells. A greedy step then moves toward (or, when frightened, away
  from) the target, without reversing unless it must.
- **States & timers.** Ghosts are `chase`, `frightened` (after a super-pacgum,
  for `super_pacgum_duration`), or `eaten` (sent home, back after
  `ghost_respawn_delay`; re-blued if the power window is still active).
- **HUD & screens.** Text is drawn from a bitmap font (one image per glyph),
  so no OS font engine is needed and the look matches the pixel art.
- **MLX-equivalence.** `renderer.py` is the only pygame module. Image scaling is
  a manual nearest-neighbour pixel loop (not `transform.scale`), timing uses the
  system clock and a sleep (not `pygame.time.Clock`), and text is image glyphs
  (not a TTF font) — each choice has a direct MiniLibX counterpart.

---

## Extra Features (beyond the subject's requirements)

Alongside everything the subject asks for, we added the following by choice.
The subject does not require them; they improve the feel and the robustness of
the game:

- **Smooth movement** — sprites interpolate between cells instead of jumping
  (the subject accepts cell-by-cell motion).
- **Distinct ghost behaviours** — Blinky chases directly, Pinky aims ahead,
  and Inky and Clyde wander to random cells (the subject allows any single
  chase behaviour).
- **Overlap-based collision** — a catch is based on the *drawn* sprites
  overlapping, and a head-on "swap" through each other is still caught, instead
  of a plain same-cell check.
- **Brief invincibility after respawning**, so the player is not instantly
  re-caught on the centre cell.
- **A styled HUD** — a framed bar with a bright rule, column dividers, a
  zero-padded score, `LV 03/10`, and an `mm:ss` timer (the subject only asks
  for the four values to be visible).
- **Visual polish** — the maze is centred with a green margin, Pac-Man and the
  ghosts face their direction, Pac-Man has an open mouth, frightened ghosts turn
  blue, and ghosts avoid reversing unless cornered.
- **Extra tunable config keys** — `super_pacgum_duration` and
  `ghost_respawn_delay`, so the power-window length and ghost-revival timing are
  configurable.

---

## General Software Architecture

The code is split into small modules, each with one responsibility. Drawing
flows **outward** through three layers — cells → pixels → screen — and only the
last layer knows about pygame.

```
pac-man.py                 entry point: load config, build Renderer + Game, run
│
├── src/config_loader.py   parse/validate the JSON config (comments, clamp, defaults)
├── src/maze.py            adapter around the external A-Maze-ing generator -> Grid
├── src/highscore.py       persistent top-10 table (load/save/validate)
│
├── src/game.py            Game: state machine (menu / playing / paused /
│                          level-done / game-over / victory / highscores) + main loop
│
├── src/level.py           Level: one playable level — places dots, player, ghosts;
│                          runs update() (move + eat + collision) and draw()
│
├── src/grid.py            Grid: the maze cells; walls, neighbours, corners, centre
├── src/entities/
│   ├── entity.py          Entity: base — cell position, timed step, interpolation
│   ├── player.py          Player: buffered-turn movement, respawn
│   └── ghost.py           Ghost: personality targeting + greedy chase/flee
│
└── src/ui/
    ├── renderer.py        Renderer: the ONLY pygame module (window, keys, pixels)
    ├── maze_view.py       MazeView: converts cells -> pixels, draws walls/sprites
    ├── hud.py             Hud: the in-game score/lives/level/time bar
    ├── menu.py            main menu + highscores screen
    └── screens.py         pause, game-over and victory screens
```

**Relationships.** `Game` owns the score, lives and the state machine; each
frame it reads keys, calls `Level.update(dt)` and `Level.draw(renderer)`, and
draws the HUD and menus. `Level` owns the gameplay but not the totals — it
returns the points won and reports when a life is lost. `Level` draws through
`MazeView`, which is the single place a cell becomes a pixel; `MazeView` and the
menus/HUD draw through `Renderer`, the only module that imports pygame. `Grid`,
the entities and the config are pure logic with no drawing.

---

## Project Management

All planning and tracking material lives in the
[`project-management/`](project-management/) directory: the project plan,
analysis and choices, team organization, timeline, risk analysis, progress
tracking and the acceptance test plan.

## Project management evidence

See [project-management/README.md](project-management/README.md) for the original
plan, actual progress, responsibilities, decisions, risks, acceptance results
and unresolved delivery blockers.
