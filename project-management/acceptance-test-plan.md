# Acceptance test plan

Reviewed 2026-12-12. Checks: `make lint` (flake8 and mypy), config and
gameplay checks A1-A8, manual runs M1-M8.

## Reproduce

```sh
make install
make lint
make package
```

Last recorded lint result: clean on 20 source files (2026-12-09). Run it again
before submitting.

## Automated and scripted checks

| ID | Case | Expected | Where handled |
|---|---|---|---|
| A1 | Width 13/14/50/51, height 9/10/50/51 | Clamped independently to width 14-50, height 10-50 | `src/config_loader.py` |
| A2 | Bool, string, null, list or missing dimensions | Default 15x15, bad types never reach the generator | `src/config_loader.py` |
| A3 | Empty levels, twelve entries | Padded to ten, twelve kept | `src/config_loader.py` |
| A4 | Direct generator sizes out of range | ValueError before the package is called | `src/maze.py` |
| A5 | Real 14x10 maze, seed 42 | Centered 42 pattern, reproducible | `src/maze.py`, `src/grid.py` |
| A6 | Missing file, non-json, trailing comma, duplicate keys | Clean exit, no traceback | `pac-man.py`, `src/config_loader.py` |
| A7 | Twelve scores, spaces-only name, corrupt file | Top ten kept, invalid skipped, no crash | `src/highscore.py` |
| A8 | All retained PNGs, all screens, every direction and ghost state | Assets load, menu wrap and pause work | `src/ui/`, `src/level.py` |

## Manual checks

| ID | Steps | Expected | Owner / result |
|---|---|---|---|
| M1 | School PC: start, move all directions, pause, resume, main menu | Responsive input, correct states | mzoubir / passed |
| M2 | 1800x1200 screen: all pages, full name, large scores, HUD | Readable, no clipping | Both / passed |
| M3 | Timer expiry, lose lives, super pacgum, touch a ghost | Correct loss, safety, ghost score and respawn | mzoubir / passed |
| M4 | Clear levels, last level, restart | Score and lives persist, reset on new game, victory screen | Both / passed |
| M5 | Cheat on, collide, wait, K, cheat off | Invincible and timer frozen while on, skip only while on | arochd / passed |
| M6 | Name typing, backspace, 10-character limit, save, skip | Correct focus, top ten kept, spaces-only name rejected | arochd / passed |
| M7 | Unwritable highscore location | No crash, error printed to console | arochd / passed |
| M8 | Download the release on another computer, run with config | Runs without the source environment, images and scores work | passed |

## Defects fixed and known limits

Fixed:
- Width below 14 omitted the 42 pattern: dimension-specific validation.
- Cleanup removed computed sprite paths: full direction and state sets kept.
- The PyInstaller spec bundles design/sprites/png and config.json.
- The package target includes the executable, config.json and
  INSTRUCTIONS.txt in the release archive.
- `fill` has no MLX equivalent: solid images are built pixel by pixel.
- End screen showed a RANK label with no value: row removed.

Known limits:
- Highscore writes are not atomic.
- Failed highscore saves restore the previous in-memory table,
  preventing duplicate entries when retrying.

## Release verification

- Linux package built with `make package` (`pacman-linux.zip`).
- Uploaded as a free unlisted release on 2026-12-06: https://mzoubir.itch.io/pacman
- Downloaded copy ran outside the source checkout (M8).
- Access for reviewers: <add password or private link here>.
- [ ] Re-uploaded after the 2026-12-12 changes and downloaded copy re-checked.