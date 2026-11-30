# Progress Log (Planned vs. Actual)

Comparison of the initial [planning.md](planning.md) schedule against actual git milestones and deliverables.

## Summary of Schedule Variance

- **Planned window:** `2026-09-20` – `2026-10-25` (~5 weeks).
- **Actual window:** `2026-09-14` – `2026-11-30` (active bursts in mid-September, late October, and mid/late November).
- **Main causes of delay / scope adjustments:**
  1. **Python 3.14 / `pygame` build issue:** Standard `pygame` had no prebuilt wheel on Python 3.14, requiring a switch to `pygame-ce` and manual pixel scaling in `Renderer` to stay strictly MLX-equivalent.
  2. **A-Maze-ing integration delay:** Gameplay initially ran against a test maze until `mazegenerator-2.1.0-py3-none-any.whl` was integrated into `src/maze.py` on `2026-11-20`–`2026-11-23`.
  3. **Feature simplification:** Ghost chase used greedy Euclidean targeting instead of BFS, and cheats were focused on `C` (invincible + freeze timer) and `K` (level skip) rather than six separate `F1`–`F6` bindings.

## Milestone Tracking

| Milestone | Planned Target | Actual Date | Key Commits / Evidence | Notes |
|---|---|---|---|---|
| Project skeleton, Makefile, `.gitignore` | 2026-09-25 | 2026-09-17 | `3d69e04`, `74ac900` | Root structure and tooling established early. |
| Config loader & validation | 2026-09-26 | 2026-09-20 | `82e9a2b`, `ca0ac5f` | OOP refactor; later updated for `levels` array and `.json` validation (`2026-11-30`). |
| Renderer, Grid & MazeView | 2026-10-02 | 2026-09-18 | `7f90bc6`, `e0a5f39`, `42f2c57` | All `pygame` calls isolated in `src/ui/renderer.py`. |
| Main menu & playable loop | 2026-10-02 | 2026-10-21 | `3815dc1`, `484e93d` | Start game, navigation, basic gameplay running. |
| Player, Ghost AI & Collision | 2026-10-09 | 2026-10-30 | `67e33e4`, `f3deff0`, `d672a51` | Added 4 ghost personalities, smooth cell interpolation, `perf_counter` timing. |
| Pause, End Screens & Highscores | 2026-10-09 | 2026-11-11 | `ffd3e7f`, `72a5afe` | Persistent top-10 JSON leaderboard and name entry. |
| Cheat mode & 10-level flow | 2026-10-16 | 2026-11-20 | `4bbba1f`, `6dd711d` | `C` / `K` cheat controls and README draft. |
| Mazegenerator integration & docstrings | 2026-10-16 | 2026-11-24 | `d44c78f`, `bd11dbc`, `09cd108` | Real generator wired in, `instructions.png` synced, `fixes-log.md` added. |
| Audit remediation (CLI, config, docs) | 2026-10-25 | 2026-11-30 | — | Enforced `.json` arg, removed 10-level cap, fixed `highscores.json` default, raised `pacgum` in `config.json`, populated PM docs. |
| Packaging (`build.spec`) & Itch.io | 2026-10-23 | Pending | — | Remaining items tracked in remediation plan. |

## Blocking Points Encountered & Resolved

1. **Clock / Scaling MLX-equivalence:** Replaced `pygame.time.Clock` with `time.perf_counter()` + `time.sleep()` and replaced `pygame.transform.scale` with manual pixel copying (`get_at`/`set_at`) in `src/ui/renderer.py`.
2. **Ghost collision mismatch:** Early logic-cell collision triggered catches before sprites visually overlapped; resolved by checking Euclidean distance between `Entity.render_position()` coordinates (`CATCH_RADIUS`).
3. **Config key drift:** `config.json` used `levels` while early loader code read `level`; resolved in `src/config_loader.py` and re-verified on `2026-11-30` to support `>= 10` levels without truncation.
4. **Instructions screen mismatch:** Old assets advertised `WASD` and `F1`–`F6`; updated `design/sprites/png/ui/instructions.png` and `design/screens/02-instructions.html` (`09cd108`).
