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
