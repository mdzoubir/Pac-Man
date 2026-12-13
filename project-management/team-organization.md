# Team organization

Reviewed 2026-12-12. Coordinate before editing a file in the other column.

## arochd - around the maze

| File | Content |
|---|---|
| `pac-man.py` | Program start, command argument |
| `src/config_loader.py` | Read and validate the config |
| `src/maze.py` | Adapter for the assigned maze package |
| `src/game.py` | Main loop, states, levels, timer |
| `src/highscore.py` | Load and save the top 10 |
| `src/cheat.py` | Cheat keys |
| `src/ui/menu.py` | Main menu, highscores, instructions |
| `src/ui/screens.py` | Pause, game over, victory, name entry |

## mzoubir - inside the maze

| File | Content |
|---|---|
| `src/grid.py` | Walls, neighbours |
| `src/level.py` | Placement, eating, collisions |
| `src/entities/` | Entity, player, ghosts |
| `src/ui/renderer.py` | Window, keys, drawing primitives (the only pygame file) |
| `src/ui/maze_view.py` | Maze and dots drawing |
| `src/ui/hud.py` | HUD bar |
| `project-management/acceptance-test-plan.md` | Test list |
| `Makefile`, `setup.cfg`, `.gitignore`, `requirements.txt` | Tooling |
| `config.json`, `pacman.spec`, `INSTRUCTIONS.txt` | Example config, build, package text |

## Both

`src/constants.py`, `README.md` and the other management files. Talk before
changing them.

## How the two sides meet

Calls go one way, from arochd's side to mzoubir's side: `config_loader` gives
values to `level`, `maze` builds a `Grid`, `game` creates and updates `Level`
and calls `Hud`, `menu` and `screens` draw through `Renderer`, `cheat` sets
flags on `Level`. If an interface changes, update every caller in the same change.

## Rules

- Only `src/ui/renderer.py` uses pygame. Every function used there needs an
  MLX equivalent (see analysis-and-choices.md).
- `main` stays working, `dev` is where work is integrated, and the other
  teammate reads changes before they are accepted.
- Run `make lint` before each commit.