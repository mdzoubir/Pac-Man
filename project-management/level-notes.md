# Level — how it works, how it runs, and the next 2 hours

Personal working notes for Simo (inside-the-maze part). Read top to bottom.

---

## 0. First, on the other PC (5 min)

```bash
cd Pac-Man
git pull                 # get the latest (make sure the last machine pushed!)
make install             # if the venv isn't there yet
```

Handy commands you'll use all session:

```bash
# Run the level in a real window (arrows / WASD to move, close window to stop)
.venv/bin/python -m tests.try_level

# Lint (must stay clean — the subject grades this)
.venv/bin/python -m flake8 .
.venv/bin/python -m mypy . --warn-return-any --warn-unused-ignores \
    --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

# Headless smoke test (no window) — paste the snippet from section 5
```

---

## 1. How the game actually runs (the call chain)

```
pac-man.py  main()
   └── Config().load(config.json)      # Ayman: read + validate the json
   └── Renderer()                      # opens the pygame window
   └── Game(config, renderer).run()    # the main loop
```

`Game.run()` (in `src/game.py`) is a `while` loop that, every frame:
1. reads keys (`renderer.get_keys()`),
2. depending on `self.state` ("MENU", "INSTRUCTIONS", …) draws that screen,
3. `renderer.show_frame()` to display and cap the FPS.

**Important:** right now `Game.run()` only handles **MENU** and **INSTRUCTIONS**.
Pressing "Start Game" sets `state = "PLAYING"`, but there is **no PLAYING branch
yet** — that's Ayman's job (wire the state machine to create a `Level` and call
`update` / `draw`). So today the full game does **not** run a level.

### Where the Level runs *today*: `tests/try_level.py`

This is your test harness — it IS a mini game loop, just for your part. It does
exactly what Ayman's PLAYING state will do later:

```python
renderer = Renderer()
level = Level(Grid(REAL_MAZE), CONFIG)      # build one level on a test maze

while running:
    for key in renderer.get_keys():         # 1. INPUT
        if key == "quit": running = False
        elif key in KEY_TO_DIRECTION:
            level.set_direction(KEY_TO_DIRECTION[key])

    points = level.update(1/60)             # 2. MOVE everything, get points
    if points: score += points
    if level.is_cleared(): running = False  # 3. STATUS: won?

    renderer.clear_screen()                 # 4. DRAW
    level.draw(renderer)
    renderer.show_frame()
```

So the per-frame cycle a Level lives in is always:
**input → `update(dt)` → status checks → `draw()` → show frame.**

---

## 2. What a `Level` is

One playable level: the **stage + referee** for everything inside the maze.
It holds the maze and what's on it (dots, super-dots, player, 4 ghosts) and
knows the rules (eating, points, getting caught).

It does **not** own the total **score** or **lives** — those belong to `game.py`
(Ayman). A Level only reports *points won this frame* (`update` return value) and
*was the player caught* (`player_caught()`). The game keeps the totals.

---

## 3. The Level methods, one by one

- **`__init__(grid, config)`** — builds the stage: reads point values from
  `config`, finds the `corners` and the `center`, creates the `player` (at the
  centre), the 4 `ghosts` (one per corner), and calls `_place_items()`.
  Also holds: `invincible_timer`, `lost_life` (for Phase 1), the cheat flags,
  and `self.view` (the drawer, created on first `draw`).

- **`_place_items()`** — runs once. Collects every *free* cell (open, not a
  corner, not the centre) and randomly scatters `pacgum_count` pacgums on them.
  `min(count, len(free))` means it never asks for more cells than exist.

- **`set_direction(direction)`** — remembers the key the player pressed
  (`player.wanted`). The turn happens later, when a wall opens.

- **`update(dt)`** — THE HEARTBEAT, called every frame:
  1. move the player; for each cell he enters, `_eat` it and add points,
  2. for each ghost: set its `target` to the player's cell, then `move` it,
  3. return the points won this frame.

- **`_eat(pos)`** — "what's on this cell?" pacgum → remove, return its points;
  super-pacgum → remove, return its points; else 0. (Phase 2 adds: a super-pacgum
  also turns ghosts frightened here.)

- **`player_caught()`** — `True` if any ghost is on the player's cell.

- **`is_cleared()`** — `True` when both dot sets are empty → level won.

- **`eat_all()`** — cheat: clear all dots (skip the level).

- **`draw(renderer)`** — renders in order: maze → pacgums → super-pacgums →
  player → ghosts. Creates the `MazeView` on the first call.

---

## 4. THE 2-HOUR SESSION

Work in order. Commit after each phase. Keep flake8 + mypy clean.

### 0:00–0:20 — Warm up
- Read sections 1–3 above.
- Open `src/level.py`, `src/entities/ghost.py`, `tests/try_level.py` and match
  them to the explanation.
- Run `.venv/bin/python -m tests.try_level`, move Pac-Man, watch the 4 ghosts
  chase him. This is your baseline.

### 0:20–1:10 — PHASE 1: life lost → respawn + short invincibility

**The problem:** `player_caught()` returns `True` on EVERY frame a ghost sits on
Pac-Man. If the game loop checks it each frame, you'd lose all lives instantly.
A catch must count **once**, then Pac-Man jumps back to the centre and gets a
brief moment of safety (invincibility) so it can't instantly re-trigger.

**Step 1.1 — a constant.** In `src/constants.py`, near the speeds:
```python
INVINCIBLE_TIME = 1.5   # seconds of safety after respawning
```

**Step 1.2 — fields** (you already added these to `__init__`, keep them):
```python
self.invincible_timer = 0.0
self.lost_life = False
```

**Step 1.3 — react inside `update`.** Add the timer tick at the top, and the
catch handling after the ghosts move. New `update`:
```python
def update(self, dt: float) -> int:
    self.invincible_timer = max(0.0, self.invincible_timer - dt)

    point = 0
    for cell in self.player.move(dt, self.grid):
        point += self._eat(cell)

    for ghost in self.ghosts:
        ghost.target = (self.player.x, self.player.y)
        ghost.move(dt, self.grid)

    # A ghost caught the player?
    caught = any(g.x == self.player.x and g.y == self.player.y
                 for g in self.ghosts)
    if caught and self.invincible_timer == 0.0 and not self.invincible:
        self.lost_life = True              # tell the game: a life is gone
        self.player.respawn(self.grid)     # back to the centre
        self.invincible_timer = INVINCIBLE_TIME

    return point
```
(Import `INVINCIBLE_TIME` at the top from `src.constants`.)

Why each part:
- `invincible_timer == 0.0` → ignore catches during the grace window.
- `not self.invincible` → the cheat flag makes Pac-Man untouchable.
- `self.player.respawn(self.grid)` already exists in `player.py`.

**Step 1.4 — make `player_caught()` fire ONCE.** Change it from the overlap
check to a one-shot flag the game reads:
```python
def player_caught(self) -> bool:
    """True once after a life is lost (consumed on read)."""
    caught = self.lost_life
    self.lost_life = False
    return caught
```

**Test it (headless)** — paste the snippet in section 5. You should see the
player get caught, `player_caught()` return `True` exactly once, and the player
position jump back to the centre. Then run `try_level.py` and let a ghost catch
you — you should flash back to the middle, not die repeatedly.

**Commit:**
```bash
git add -A && git commit -m "Level: life lost -> respawn + short invincibility"
```

### 1:10–2:00 — PHASE 2 (start): super-pacgum → frightened ghosts that flee

**Goal:** eating a super-pacgum makes every ghost run away for a few seconds.

**Step 2.1 — a duration.** `CONFIG` in `try_level.py` doesn't have it yet, so add
a default read in `Level.__init__`:
```python
self.super_duration = config.get("super_pacgum_duration", 7)
self.frightened_timer = 0.0
```
(Use `.get(..., 7)` so it works even if the key is missing.)

**Step 2.2 — trigger it in `_eat`.** When a super-pacgum is eaten, start the
timer and flip every ghost to `"frightened"`:
```python
if pos in self.super_pacgums:
    self.super_pacgums.remove(pos)
    self.frightened_timer = self.super_duration
    for ghost in self.ghosts:
        ghost.state = "frightened"
    return self.points_per_super_pacgum
```

**Step 2.3 — flee logic in the ghost.** In `src/entities/ghost.py`,
`choose_direction`, the only change is: when frightened, pick the FARTHEST
neighbour instead of the closest. You currently do:
```python
best = neighbours[distances.index(min(distances))]
```
Make it depend on state:
```python
if self.state == "frightened":
    best = neighbours[distances.index(max(distances))]
else:
    best = neighbours[distances.index(min(distances))]
```

**Step 2.4 — count the timer down in `update`.** Near the top, after ticking
`invincible_timer`:
```python
if self.frightened_timer > 0.0:
    self.frightened_timer = max(0.0, self.frightened_timer - dt)
    if self.frightened_timer == 0.0:
        for ghost in self.ghosts:
            ghost.state = "chase"      # back to normal
```

**Test:** in `try_level.py`, walk into a corner (super-pacgum). The ghosts should
turn and flee for ~7 seconds, then resume chasing. (They'll still look the same
sprite — the frightened *sprite* and eating-a-ghost logic is the NEXT session,
Phase 2 steps 2.4–2.5 in the main plan.)

**Commit:**
```bash
git add -A && git commit -m "Level+Ghost: super-pacgum makes ghosts flee"
```

> Note: do NOT change `constants.py` colours — the palette is **green** (we
> decided). If a colour looks wrong, it's an uncommitted edit; check with Ayman.

---

## 5. Headless smoke test (copy-paste)

Run from the project root. No window; just proves it doesn't crash and prints state.

```bash
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy .venv/bin/python -c "
from tests.fake_maze import REAL_MAZE
from src.grid import Grid
from src.level import Level
from src.ui.renderer import Renderer
CONFIG = {'points_per_pacgum':10,'points_per_super_pacgum':50,
          'points_per_ghost':200,'pacgum':150}
r = Renderer(800,600); lvl = Level(Grid(REAL_MAZE), CONFIG)
for i in range(600):
    lvl.update(1/60); lvl.draw(r)
    if lvl.player_caught():
        print('caught+reported at frame', i, '| player now at',
              (lvl.player.x, lvl.player.y))
print('done, no crash'); r.close()
"
```

---

## 6. If you get stuck

- **flake8/mypy errors** — fix before committing; don't let them pile up.
- **A constant looks wrong (black bg, blue walls, etc.)** — it's an uncommitted
  edit on the shared `constants.py`; revert that line, tell Ayman. Palette is green.
- **`min([])` / empty list crash** — a cell had no open neighbours; the guard
  `if not neighbours: return` in `ghost.py` handles it. Don't `raise` — raising
  IS a crash (the subject forbids tracebacks).
- **Can't see ghosts move in `try_level.py`** — make sure you pulled, and that
  `GHOST_SPEED` exists in `constants.py`.

## 7. After these 2 hours (next session, don't start now)
- Phase 2 rest: eat a frightened ghost (points → `"eaten"` → go home → respawn
  after a delay), frightened sprites + blink.
- Phase 3: `hud.py` (score, lives, level, time).
- Phase 4: facing-direction sprites, Pac-Man mouth animation, the
  "player & ghost swap cells in one step" missed-catch bug, and `tests/test_ghost.py`.

Push before you close the machine:
```bash
git push
```
