# Who works on which file

Put this file in `project-management/file-ownership.md`.
It also counts as evidence for the "team organization" part of the subject.

**The rule: never edit a file in the other person's column.**
If you need something changed there, ask them. This is what stops merge conflicts
when two people work on the same project every day.

---

## AYMAN — files side

| File | What is inside |
|---|---|
| `pac-man.py` | Start of the program, reads the command argument |
| `src/config_loader.py` | Read the config file and fix the bad values |
| `src/maze.py` | Call the other group's package, turn it into our grid |
| `src/level.py` | Build one level: place Pac-Man, the ghosts and the dots |
| `src/highscore.py` | Save and load the 10 best scores |
| `src/ui/menu.py` | Main menu, best scores screen, how-to-play screen |
| `src/ui/screens.py` | Pause, game over, you win, name box |
| `Makefile` | The 6 commands |
| `setup.cfg` | flake8 and mypy settings |
| `.gitignore` | Files git must ignore |
| `requirements.txt` | The libraries we need |
| `config.json` | Example config file |
| `build.spec` | The itch.io build |
| `README.md` | The documentation |
| `assets/` | Images and font |

---

## SIMO — game side

| File | What is inside |
|---|---|
| `src/grid.py` | The map: walls, corridors, neighbours, middle, corners |
| `src/entities/entity.py` | Base class for everything that moves |
| `src/entities/player.py` | Pac-Man: movement, lives |
| `src/entities/ghost.py` | The 4 ghosts: chase, run away, get eaten |
| `src/entities/pacgum.py` | The small dots and the big dots |
| `src/game.py` | The main loop and the game states |
| `src/cheat.py` | The F1 to F8 cheat keys |
| `src/ui/renderer.py` | The window and all the drawing |
| `src/ui/hud.py` | The top bar: score, lives, level, time |
| `tests/` | The tests |
| `project-management/acceptance-test-plan.md` | The test list |

---

## BOTH — talk before changing

| File | Why |
|---|---|
| `src/constants.py` | The shared words: Tile, Direction, GameState, colours, keys. Both of us import it |
| `project-management/` (other files) | We write them together |

---

## Important change from the first plan

We split the old `level.py` into **two** files:

- `src/grid.py` → SIMO. The map itself (is this square a wall? what is next to it?)
- `src/level.py` → AYMAN. What we put on the map (Pac-Man in the middle, ghosts in the corners, dots in the corridors)

**Why:** Grid is Simo's task 2 and Level is Ayman's task 5. They happen on the same
days. If both classes stay in one file, we edit the same file at the same time and
we get conflicts every day.

Do this split on day 1, before writing any code.

---

## Where our two sides meet

```
AYMAN                                SIMO
-----                                ----
config_loader.py
      |
      v
   maze.py  ---- makes a Grid ---->  grid.py (the Grid class)
      |                                   |
      v                                   v
   level.py ---- gives the level ---> game.py
      |                                   |
      v                                   v
menu.py / screens.py <--- called by --- game.py
                                          |
                                          v
                              renderer.py / hud.py
```

The connection is small on purpose:

- Ayman's `maze.py` **makes** a Grid. Simo's `grid.py` **owns** the Grid class.
- Ayman **uses** Grid, he never modifies `grid.py`.
- Simo's `game.py` **uses** the level and the menus, he never modifies them.

As long as the Grid functions we agree on day 1 do not change, we can both work
every day without waiting for each other.

---

## Rules for pygame

Only `src/ui/renderer.py` is allowed to use pygame.

Everything else works with numbers and grid positions. Two reasons:

1. The subject says every function we use must have an MLX equivalent. With one
   file, the teacher can check it in 2 minutes.
2. We can test the game logic without opening a window.

---

## Git

- `main` = always works
- `dev` = where we put our work together
- One branch per task: `feat/config-loader`, `feat/ghost-ai`, `fix/pause-timer`

Before starting a task:
```sh
git checkout dev
git pull
git checkout -b feat/my-task
```

When the task is finished: push, open a pull request to `dev`, and the other one
reads it before merging.

**Nobody pushes to `main` alone.** With only 2 people, the other one reading your
code is the only check we have.