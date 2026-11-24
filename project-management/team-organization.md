# Who works on which file

Put this file in `project-management/file-ownership.md`.
It also counts as evidence for the "team organization" part of the subject.

**The rule: never edit a file in the other person's column.**
If you need something changed there, ask them. This is what stops merge conflicts
when two people work on the same project every day.

---

## AYMAN — around the maze

| File | What is inside |
|---|---|
| `pac-man.py` | Start of the program, reads the command argument |
| `src/config_loader.py` | Read the config file and fix the bad values |
| `src/maze.py` | Call the other group's package, turn it into our Grid |
| `src/game.py` | The main loop and the game states, the 10 levels, the timer |
| `src/highscore.py` | Save and load the 10 best scores |
| `src/cheat.py` | The cheat keys |
| `src/ui/menu.py` | Main menu, best scores screen, how-to-play screen |
| `src/ui/screens.py` | Pause, game over, you win, name box |
| `Makefile`, `setup.cfg`, `.gitignore`, `requirements.txt` | Tooling |
| `config.json` | Example config file |
| `build.spec` | The itch.io build |

---

## SIMO — inside the maze

| File | What is inside |
|---|---|
| `src/grid.py` | The map: walls of each cell, neighbours |
| `src/level.py` | One level: place Pac-Man, the ghosts and the dots, eating, collisions |
| `src/entities/entity.py` | Base class for everything that moves |
| `src/entities/player.py` | Pac-Man: movement and drawing |
| `src/entities/ghost.py` | The 4 ghosts: chase, run away, get eaten, and their drawing |
| `src/ui/renderer.py` | The window, the keys and the drawing primitives |
| `src/ui/maze_view.py` | Draw the maze and the dots |
| `src/ui/hud.py` | The top bar: score, lives, level, time |
| `tests/` | The tests |
| `project-management/acceptance-test-plan.md` | The test list |

---

## BOTH — talk before changing

| File | Why |
|---|---|
| `src/constants.py` | Colours, key names, game states. Both of us import it |
| `README.md` | Each writes the sections of his part |
| `project-management/` (other files) | We write them together |

---

## Where our two sides meet

Each of us owns a whole feature: the logic **and** the drawing.
The calls only go one way, from Ayman's side to Simo's side:

```
AYMAN                                   SIMO
-----                                   ----
config_loader.py ──── config values ──► level.py
maze.py ─────────── makes a Grid ─────► grid.py
game.py ─────────── creates / updates ► level.py
game.py ─────────── calls ────────────► hud.py
menu.py, screens.py ── draw with ─────► renderer.py
cheat.py ────────── sets flags on ────► level.py
```

- Simo never waits for Ayman: until the real config is ready, he uses a plain
  dict with the default values.
- Ayman never waits for Simo: the functions he calls (see section 3 of
  `planning.md`) exist from Day 1 as stubs that return fake values.

As long as those functions do not change, we can both work every day without
waiting for each other.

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