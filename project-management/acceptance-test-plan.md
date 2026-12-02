# Acceptance Test Plan

Verification checklist covering CLI, configuration, maze generation, gameplay, highscores, UI, and static analysis.

## 1. Static Analysis & Code Standards

| Test ID | Feature / Requirement | How Tested | Expected Result | Latest Result |
|---|---|---|---|---|
| ST-01 | Flake8 compliance | `.venv/bin/flake8 .` | Exit 0, zero warnings/errors | **PASS** (2026-11-30) |
| ST-02 | Mypy mandatory flags | `.venv/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs` | Success in all 20 source files | **PASS** (2026-11-30) |
| ST-03 | Mypy `--strict` | `.venv/bin/mypy . --strict` | 0 errors | **FAIL** (1 error: untyped `mazegenerator` import in `src/maze.py:5`) |

## 2. CLI & Configuration Handling

| Test ID | Feature / Requirement | How Tested | Expected Result | Latest Result |
|---|---|---|---|---|
| CF-01 | Missing / extra CLI arguments | `python3 pac-man.py` and `python3 pac-man.py config.json extra` | Usage message on `stderr`, exit 1, no traceback | **PASS** (2026-11-30) |
| CF-02 | Non-`.json` config filename | `python3 pac-man.py config.txt` | Clear error message on `stderr`, exit 1, no traceback | **PASS** (2026-11-30) |
| CF-03 | Missing file / invalid JSON / directory | Run with nonexistent path, broken JSON, and `.` | Clear `Error: ...` message, exit 1, no traceback | **PASS** (2026-11-30) |
| CF-04 | `#` and `//` comment lines | Load JSON with `#` and `//` comment lines | Comments stripped, config parsed | **PASS** (2026-11-30) |
| CF-05 | Clamping, wrong types (`bool`, `float`), unknown keys | Load faulty dicts via `Config.validate` | Out-of-range clamped, wrong types defaulted (`bool` rejected as `int`), unknown keys ignored | **PASS** (2026-11-30) |
| CF-06 | `levels` count handling (`< 10` and `> 10`) | Load 2-level and 12-level configs | 2-level padded to 10; 12-level keeps all 12 levels | **PASS** (2026-11-30) |
| CF-07 | Empty `highscore_filename` & default | Load `{}` and `{"highscore_filename": "   "}` | Falls back to `"highscores.json"` with `[config]` note | **PASS** (2026-11-30) |

## 3. Maze Generation & Highscores

| Test ID | Feature / Requirement | How Tested | Expected Result | Latest Result |
|---|---|---|---|---|
| MZ-01 | `A-Maze-ing` integration (`perfect=False`) | Generate mazes across `10x10` to `50x50` | Valid `Grid`, `seed` deterministic on Level 1, random afterward | **PASS** (2026-11-30) |
| MZ-02 | Full maze reachability | BFS from `grid.center()` across 28 mazes | All non-`"42"` cells reachable | **PASS** (2026-11-30) |
| HS-01 | Missing / corrupt highscore file | `HighscoreTable.load()` on missing and malformed JSON | Starts empty cleanly without crashing | **PASS** (2026-11-30) |
| HS-02 | Name & score validation + Top-10 cap | `add()` with invalid chars, >10 chars, negative/bool scores, >10 entries | Raises `ValueError` on invalid input; keeps top 10 sorted descending | **PASS** (2026-11-30) |

## 4. Gameplay, UI & Packaging (Known Open Items)

| Test ID | Feature / Requirement | How Tested | Expected Result | Latest Result |
|---|---|---|---|---|
| UI-01 | All screens render without crash | Headless SDL (`SDL_VIDEODRIVER=dummy`) render of Menu, Highscores, Level 1 & 10, Pause, Game Over, Victory | All screens render cleanly | **PASS** (2026-11-30) |
| GP-01 | Cheat mode (`C` invincibility + timer freeze, `K` skip) | Verify `CheatMode.handle_key` & `Level.eat_all()` | `C` toggles invincibility/timer; `K` only skips when `C` is active | **PASS** (2026-11-30) |
| GP-02 | Eaten ghost visuals & Inky/Clyde `"42"` targets | Code & render inspection | Eyes sprite for eaten ghosts; valid non-`"42"` targets | **OPEN** (tracked in remediation plan Phase 2) |
| UI-02 | End-screen `RANK` value & dynamic `/N` levels | Visual screenshot inspection | Numeric rank displayed and dynamic total level count | **OPEN** (tracked in remediation plan Phase 3) |
| PK-01 | PyInstaller `make build` & Itch.io build | Inspect `build.spec` and `requirements.txt` | Executable builds cleanly and launches standalone | **OPEN** (`build.spec` empty; tracked in Phase 1.1–1.2) |

---

## Historical local record (2026-11-23)

The following records the earlier delivery session. Its statuses apply to that
session; the current plan above takes precedence where work has since changed.

# Acceptance test plan

Prepared 2026-11-23 from executable tests and code review. Final interactive
acceptance belongs to Zoubir under the agreed split. Automated/headless results
must not be mistaken for a complete manual playtest.

| Feature | Procedure | Latest result |
|---|---|---|
| Config basics | pytest tests/test_config_loader.py | Run during delivery verification; see execution record below |
| Duplicate keys | top-level and nested duplicate-key regression | Run during delivery verification |
| Fixed/random mazes | pytest tests/test_maze.py | Run during delivery verification |
| Movement/grid/level | pytest tests | Run during delivery verification |
| Menu/screens/HUD | SDL dummy-driver rendering smoke test | Run during delivery verification |
| Highscores | temporary-file add/save/load, top ten and invalid input | Run during delivery verification |
| Native packaging | PyInstaller build and executable smoke launch | Run during delivery verification |
| New game / pause / levels | Manual Start, move, P, resume, C/K progression | Pending Zoubir |
| Win/loss name entry | Manual limits, Backspace, Save/Skip, persistence after restart | Pending Zoubir |
| Real input and visuals | Observe sprites, power-up expiry, collisions and HUD on actual display | Pending Zoubir |
| Downloaded release | Install/launch on another machine without project venv | Pending upload |

## Defects and known limitations

- Duplicate config keys previously overwrote silently; parser now rejects them.
- Old config tests expected pre-clamping rules; updated before the Nov 20 merge.
- Save interruption and failed-save duplicate retry remain deferred highscore issues.
- Rank badge and static instructions are not claimed complete.
- This document records no invented interactive test results.

## Execution record

Results will be appended after checks finish in this delivery session.

2026-11-23, local Python 3.13.16:

- `python -m pytest tests -q`: **44 passed**.
- `python -m flake8 .`: **passed**, no diagnostics.
- Required mypy flags: **passed**, no issues in 29 source files at that check.
- Duplicate-key tests include both top-level and nested objects.
- A previous platform-specific build passed startup checks but was removed at
  the team's request. The current platform-neutral spec and required-argument
  launcher must be rebuilt and verified before release.
- No platform upload, second-machine launch or manual peer approval is claimed.
