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

---

## Historical local record (2026-11-23)

The following records the earlier delivery session. Its statuses apply to that
session; the current plan above takes precedence where work has since changed.

# Timeline and planned versus actual work

The original `planning.md` targeted 2026-10-25; Aiman later set a personal target
of October 28 in the planning discussion. Both elapsed before the latest work.
Git history is the evidence for actual dates; exact hours worked were not tracked.

| Phase | Original plan | Actual evidence | Status on 2026-11-23 |
|---|---|---|---|
| Structure and config | Week 1, Sep 26–Oct 2 | Sep 14–17 commits | Implemented; later validation fixes |
| Playable maze | Week 1 | Oct commits, menu work | Implemented |
| Ghosts/HUD | Weeks 2–3 | Oct 28–30 and Nov 13 updates | Implemented with remaining visual checks |
| Full game/end screens | Week 2 | Nov 11 feature commit `72a5afe` | Implemented |
| Merge and config/cheats | Week 3 | Nov 20 merge `4bbba1f` | Implemented |
| Packaging/docs | Week 4 | Current Nov 23 delivery work | In progress |
| Platform deployment/defense | Oct 24–25 | No verified deployment record | Pending |

```mermaid
gantt
    title Actual milestones evidenced by Git (dates, not measured effort)
    dateFormat YYYY-MM-DD
    section Foundation
    Repository structure :milestone, 2026-09-14, 0d
    Config and tooling :milestone, 2026-09-17, 0d
    section Gameplay
    Ghost and duration integration :milestone, 2026-10-28, 0d
    Smooth movement :milestone, 2026-10-30, 0d
    section Application
    End screens and persistence :milestone, 2026-11-11, 0d
    Config and cheat merge :milestone, 2026-11-20, 0d
    section Delivery
    Packaging and documentation review :milestone, 2026-11-23, 0d
```

Remaining sequence: complete local build/checks → confirm author logins and AI
statement → manual peer playtest → free unlisted/private upload → second-machine
verification. No new deadline is invented here.
