# Next 8 hours — finish the ghosts, HUD, animation, tests

Personal working notes for Simo (inside-the-maze part). Phase 1 (life lost →
respawn + invincibility, ghosts flee on super-pacgum) is **done**. This plan
finishes your part. Work top to bottom; commit after every block.

---

## 0. Setup & commands (same as before)

```bash
cd Pac-Man && git pull && make install        # if needed

.venv/bin/python -m tests.try_level            # play it in a window
.venv/bin/python -m flake8 .                   # must stay clean
.venv/bin/python -m mypy . --warn-return-any --warn-unused-ignores \
    --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
```

Headless smoke test snippet is at the bottom (section R).

Rules to keep in mind all session:
- **No `raise` for in-game situations** — handle gracefully (`return`). A traceback = fail.
- **Don't touch colours in `constants.py`** — palette is green; a wrong colour is an uncommitted edit, revert it and tell Ayman.
- **flake8 + mypy clean before every commit.**
- You're testing through `tests/try_level.py` until Ayman wires the PLAYING state.

---

## BLOCK A (0:00–2:00) — Eat a frightened ghost; eaten ghost goes home

Right now a super-pacgum makes ghosts flee, but touching any ghost still kills
you. Goal: a **frightened** ghost is **eaten** (points), turns into eyes, goes
back to its corner, waits, then revives.

### A.1 — Give each ghost a home and a respawn timer
In `src/entities/ghost.py`, `__init__`, add (no new parameters — the start cell
IS the corner):
```python
self.home = (x, y)
self.respawn_timer = 0.0
```

### A.2 — A respawn-delay constant
In `src/constants.py`:
```python
GHOST_RESPAWN_DELAY = 5.0   # seconds an eaten ghost waits at home
```

### A.3 — Rewrite the collision block in `Level.update`
Replace the current `caught = any(...)` + life-lost block with one loop that
**splits by ghost state**:
```python
for ghost in self.ghosts:
    if ghost.x != self.player.x or ghost.y != self.player.y:
        continue                       # not on the player
    if ghost.state == "frightened":
        point += self.points_per_ghost # eat it
        ghost.state = "eaten"
    elif ghost.state == "chase":
        if self.invincible_timer == 0.0 and not self.invincible:
            self.lost_life = True
            self.player.respawn(self.grid)
            self.invincible_timer = INVINCIBLE_TIME
            break                      # one life per frame
    # "eaten" ghost on the player → ignore (it's just eyes)
```
(`point` is the local you already return; eaten-ghost points ride along in it.)

### A.4 — Make eaten ghosts travel home, wait, revive
Change the ghost-move loop in `update` so an eaten ghost aims at its corner and
freezes there while the timer runs:
```python
for ghost in self.ghosts:
    if ghost.state == "eaten":
        if (ghost.x, ghost.y) == ghost.home:
            ghost.respawn_timer += dt
            if ghost.respawn_timer >= GHOST_RESPAWN_DELAY:
                ghost.state = "chase"
                ghost.respawn_timer = 0.0
            continue                   # sit still at home while waiting
        ghost.target = ghost.home
    else:
        ghost.target = (self.player.x, self.player.y)
    ghost.move(dt, self.grid)
```
Note: an eaten ghost uses the normal `min`-distance path in `choose_direction`
(it's not "frightened"), so it walks the shortest way to `home`. No ghost change
needed — only the `target` differs.

> Order matters: do A.4 (move) **before** A.3 (collision), same as now — move
> everyone, then check who's on the player.

### A.5 — Test
`try_level.py`: eat a super-pacgum, chase a fleeing ghost, walk into it →
score jumps, it turns to eyes (still the old sprite for now), heads to its
corner, pauses ~5 s, then rejoins the chase. Commit:
```bash
git add -A && git commit -m "Level: eat frightened ghost -> eyes -> home -> respawn"
```

---

## BLOCK B (2:00–3:30) — Ghost sprites: facing, frightened, eyes, blink

Ghosts currently always draw `*_right_a`. Make the sprite match **direction and
state**.

### B.1 — An animation clock
In `Level.__init__`: `self.anim = 0.0`. At the top of `update`: `self.anim += dt`.
A helper for the a/b blink frame (0.15 s each):
```python
def _frame_ab(self) -> str:
    return "a" if int(self.anim / 0.15) % 2 == 0 else "b"
```

### B.2 — Pick the ghost sprite by state in `Level.draw`
Replace the fixed name with:
```python
from src.constants import DIRECTION_NAMES   # at top

colors = ["blinky", "pinky", "inky", "clyde"]
for ghost in self.ghosts:
    facing = DIRECTION_NAMES.get(ghost.direction, "right")
    ab = self._frame_ab()
    if ghost.state == "eaten":
        name = f"ghost_eyes_{facing}@4x.png"
    elif ghost.state == "frightened":
        # blink between frightened / frightened_end in the last 2 s
        if self.frightened_timer < 2.0 and int(self.anim / 0.2) % 2 == 0:
            name = f"ghost_frightened_end_{ab}@4x.png"
        else:
            name = f"ghost_frightened_{ab}@4x.png"
    else:  # chase
        name = f"ghost_{colors[ghost.ghost_id]}_{facing}_{ab}@4x.png"
    self.view.draw_sprite_at(ghost.x, ghost.y, name, GHOST_SIZE)
```
(Sprite names exist — check `design/sprites/png/` if unsure: `ghost_eyes_up@4x.png`,
`ghost_frightened_a@4x.png`, `ghost_frightened_end_b@4x.png`, etc.)

### B.3 — Test & commit
Eat a super-pacgum and watch: ghosts turn blue, blink near the end, and eaten
ones show eyes pointing where they move. Chase sprites face their direction.
```bash
git add -A && git commit -m "Ghost sprites by direction and state (frightened/eyes/blink)"
```

---

## BREAK (3:30–3:45)

---

## BLOCK C (3:45–5:15) — HUD (`src/ui/hud.py`)

The top bar: score, lives, level, time left (see `design/screens/05-playing.png`).
Pure drawing — the game passes the numbers in.

### C.1 — Write `draw_hud`
`src/ui/hud.py`:
```python
from src.ui.renderer import Renderer


def draw_hud(renderer: Renderer, score: int, lives: int,
             level: int, time_left: float) -> None:
    """Draw the top bar: score, level, time, lives."""
    renderer.draw_text(f"SCORE {score:05d}", 20, 8)
    renderer.draw_text(f"LV {level:02d}/10", 300, 8)
    minutes, seconds = divmod(int(time_left), 60)
    renderer.draw_text(f"TIME {minutes:02d}:{seconds:02d}", 460, 8)
    renderer.draw_text(f"LIVES {lives}", 680, 8)
```
(Positions are rough — tune them to your window width. `draw_text` already exists
in `renderer.py`.)

### C.2 — Test it from `try_level.py`
Temporarily call `draw_hud(renderer, score, 3, 1, 72)` each frame in
`try_level.py` to see it. Confirm it reads right, then commit:
```bash
git add -A && git commit -m "HUD: score, lives, level, time"
```

---

## BLOCK D (5:15–6:45) — Pac-Man animation + the swap-through bug

### D.1 — Pac-Man mouth animation + facing
In `Level.draw`, replace the fixed `pacman@4x.png` with a framed, facing sprite.
Frames loop 0→1→2→1 (see the sprite sheet note):
```python
facing = DIRECTION_NAMES.get(self.player.direction, "right")
frames = [0, 1, 2, 1]
f = frames[int(self.anim / 0.06) % 4]
self.view.draw_sprite_at(self.player.x, self.player.y,
                         f"pacman_{facing}_{f}@4x.png", PLAYER_SIZE)
```
(If Pac-Man isn't moving you can freeze on frame 1, but looping is fine for now.)

### D.2 — The swap-through collision bug
If Pac-Man and a ghost move **toward each other** and trade cells in one step,
they never share a cell, so the catch is missed. Fix: also count a catch when
they **swapped**. You need last-frame positions.

- In `Entity.__init__`: `self.prev = (x, y)`. In `Entity.move`, just before you
  change `x`/`y`, set `self.prev = (self.x, self.y)`.
- In the collision loop (A.3), also treat it as a catch when
  `ghost.prev == (player.x, player.y)` **and** `player.prev == (ghost.x, ghost.y)`.

Keep the same state split (frightened → eat, chase → life). Test by lining Pac-Man
up head-on with a ghost in a straight corridor.

### D.3 — Commit
```bash
git add -A && git commit -m "Pac-Man animation + fix swap-through missed catch"
```

---

## BLOCK E (6:45–8:00) — Edge cases, unit tests, final pass

### E.1 — Quick edge cases
- **Two ghosts eaten in one frame**: the A.3 loop already handles it (each adds
  points) — just confirm it doesn't also cost a life (it shouldn't; different states).
- **Dying on the last pacgum**: make sure `is_cleared()` and the life-lost path
  don't fight. Decide the order in `update` (eat first, then collisions) — it
  already is. Just verify no crash when the board empties the same frame you die.

### E.2 — Unit tests `tests/test_ghost.py`
Use a tiny hand-made grid (see `tests/fake_maze.py` for the style). Test:
```python
# pseudo-outline — write real asserts
# 1. chase: ghost one step from target picks the closer cell
# 2. no-reversal: ghost doesn't pick the cell it came from when others exist
# 3. flee: state="frightened" picks the FARTHER cell
# 4. walled cell: choose_direction on a cell with no neighbours does NOT crash
```
Run: `.venv/bin/python -m pytest tests/test_ghost.py -q`

### E.3 — Final pass
```bash
.venv/bin/python -m flake8 .
.venv/bin/python -m mypy . --warn-return-any --warn-unused-ignores \
    --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
.venv/bin/python -m pytest -q
git add -A && git commit -m "Ghost unit tests + edge cases"
git push
```

---

## R. Reference

**Sprite names** (`design/sprites/png/`, all end `@4x.png`):
- Pac-Man: `pacman_{right|left|up|down}_{0|1|2}`, death `pacman_death_{0..5}`
- Ghost chase: `ghost_{blinky|pinky|inky|clyde}_{right|left|up|down}_{a|b}`
- Frightened: `ghost_frightened_{a|b}`, ending `ghost_frightened_end_{a|b}`
- Eyes (eaten): `ghost_eyes_{right|left|up|down}`
- Items: `pacgum`, `super_pacgum_{0|1}`

**Direction → name:** `DIRECTION_NAMES` in `constants.py`
(`NORTH→"up", EAST→"right", SOUTH→"down", WEST→"left"`). Use
`DIRECTION_NAMES.get(entity.direction, "right")` — the `.get` default covers the
start, when `direction` is `None`.

**Config keys you may read** (use `config.get(key, default)` so a missing key
never crashes): `super_pacgum_duration` (→ `RUN_AWAY_DURATION` you hardcoded is
fine too), `ghost_respawn_delay`, `points_per_ghost`.

**Headless smoke test:**
```bash
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy .venv/bin/python -c "
from tests.fake_maze import REAL_MAZE
from src.grid import Grid
from src.level import Level
from src.ui.renderer import Renderer
CONFIG = {'points_per_pacgum':10,'points_per_super_pacgum':50,
          'points_per_ghost':200,'pacgum':150}
r = Renderer(800,600); lvl = Level(Grid(REAL_MAZE), CONFIG)
for i in range(1800):
    pts = lvl.update(1/60); lvl.draw(r)
    if lvl.player_caught(): print('life lost at frame', i)
print('states:', [g.state for g in lvl.ghosts], '| no crash'); r.close()
"
```

## If you get stuck
- `KeyError` on a sprite name → the file doesn't exist; `ls design/sprites/png/`
  and match the exact name (frames are `a`/`b` for ghosts, `0`/`1`/`2` for Pac-Man).
- `min([])` crash → an empty neighbour list; the guard `if not neighbours: return`
  in `ghost.py` handles it. Never `raise`.
- Something won't move → check `GHOST_SPEED` / `PLAYER_SPEED` exist and you pulled.
- Lost on a step → leave it, commit what works, and I'll review when you're back.

## After these 8 hours (next time)
- Facing/animation polish, death animation (`pacman_death_*`).
- Sync with Ayman: the PLAYING state in `game.py` so the full game runs the level.
- `make lint` clean, then start the README Implementation + Architecture sections.

**Push before closing the machine:** `git push`
