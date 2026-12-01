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

---

## Historical local record (2026-11-23)

The following records the earlier delivery session. Its statuses apply to that
session; the current plan above takes precedence where work has since changed.

# Progress log

Source: repository history and this working session. Dates below are evidence
of commits/checks, not claims that all functionality was finished that day.

| Date | Evidence | Outcome / deviation |
|---|---|---|
| 2026-09-14 | `3f38e00`, `5dff1d5`, `3d69e04` | Ignore rules, plan and skeleton |
| 2026-09-17 | `74ac900`, `4190b4b`, `031e895` | Makefile and initial config loading |
| 2026-10-28 | `32d20d3`, `a929220` | Duration/maze sizing and collision work |
| 2026-10-30 | `f3deff0`, `d672a51` | Ghost target variations and smooth movement |
| 2026-11-11 | `72a5afe`, `b97bf64` | End screens, progression, persistence and integration |
| 2026-11-13 | `79f6004` | Teammate cleanup and UI changes |
| 2026-11-20 | `4bbba1f` | Resolved merge, unified cheats and ten-level limit |
| 2026-11-23 | Current delivery session | Duplicate-key handling, packaging and documentation; checks recorded in acceptance plan |

The original October schedule slipped: integration, UI iteration, error handling
and understanding the implementation continued into November. No retrospective
hours or daily meetings are fabricated. Empty documentation/build files remained
release blockers until this session.

## Blocking points and decisions

- Early gameplay used `tests.fake_maze`; the supplied external generator was
  later installed and adapted without modifying its wheel.
- Shared game/HUD/renderer changes caused merge conflicts. Resolution retained
  generated levels, end screens and cheats plus Zoubir's HUD and movement.
- New rules invalidated older config tests; expectations were updated explicitly.
- Machine-specific window sizing was reduced at startup to 1000x750.
- Atomic highscore writes and retry rollback were deliberately deferred and remain
  tracked technical debt, not completed work.
- Author logins, platform ownership/link and final AI disclosure need team input.

## Next review

Aiman: native build, setup, README, deployment and config error handling.
Zoubir: interactive acceptance review of collisions, ghost visuals, HUD and controls.
Both: confirm release metadata, document any new bugs, and verify downloaded build.

## Delivery verification update (2026-11-23)

44 tests passed; flake8 and required mypy checks passed. Packaging configuration,
controls and documents were prepared. Platform-specific launch behavior and its
artifacts were removed at Aiman's request: source and executable both require a
config argument and use the configured highscore path. Rebuild and verify the
intended distribution before upload. Deployment remains pending.
