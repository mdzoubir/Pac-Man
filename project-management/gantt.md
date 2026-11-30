# Project Timeline & Gantt

Timeline of planned vs. actual execution across the repository history (`2026-09-14` to `2026-11-30`).

## Milestone Gantt Overview

| Phase / Workstream | Owner | Planned Dates | Actual Dates | Status |
|---|---|---|---|---|
| Repo setup, Makefile, `.gitignore`, planning | Mohamed (`mzoubir`), Aiman (`arochd`) | 2026-09-14 – 2026-09-25 | 2026-09-14 – 2026-09-20 | Done |
| Config loader & validation (`src/config_loader.py`) | Aiman | 2026-09-26 – 2026-10-02 | 2026-09-17 – 2026-09-20 (revised 2026-11-17, 2026-11-30) | Done |
| MLX-equivalent renderer & grid (`renderer.py`, `grid.py`, `maze_view.py`) | Mohamed | 2026-09-26 – 2026-10-02 | 2026-09-18 – 2026-10-20 | Done |
| Core gameplay loop, player movement, menus (`game.py`, `player.py`, `menu.py`) | Mohamed, Aiman | 2026-09-26 – 2026-10-02 | 2026-10-19 – 2026-10-23 | Done |
| Ghost AI, frightened/eaten states, collision & HUD (`ghost.py`, `level.py`, `hud.py`) | Mohamed | 2026-10-03 – 2026-10-09 | 2026-10-21 – 2026-10-30 | Done |
| Pause screen, end screens, highscores (`screens.py`, `highscore.py`) | Aiman | 2026-10-03 – 2026-10-09 | 2026-10-25 – 2026-11-11 | Done |
| Cheat mode, `mazegenerator` integration, lint & docstrings | Aiman, Mohamed | 2026-10-10 – 2026-10-16 | 2026-11-17 – 2026-11-24 | Done |
| Documentation, audit fixes & final polish | Mohamed, Aiman | 2026-10-17 – 2026-10-25 | 2026-11-24 – 2026-11-30 | In Progress |
| PyInstaller packaging (`build.spec`) & Itch.io release | Aiman | 2026-10-10 – 2026-10-23 | Pending | Pending |

## Weekly Execution Flow

```
Sep 14–20   [Setup] Skeleton, Makefile, config_loader, Grid, Renderer, MazeView
Oct 19–23   [Core]  Main menu, game start, player movement, super-pacgum, HUD
Oct 24–30   [AI]    Ghost personalities, corner respawn, smooth interpolation, frame dt
Nov 11–20   [Meta]  10-level progression, end screens, highscores, cheat mode, README
Nov 22–24   [Fix]   A-Maze-ing wheel integration, docstrings, instructions PNG, fixes log
Nov 30      [Audit] CLI .json guard, config level cap & defaults fix, pacgum tuning, docs
```
