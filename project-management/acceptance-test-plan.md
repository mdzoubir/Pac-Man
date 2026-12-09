# Acceptance test plan and execution record

Reviewed 2026-12-09. Verification combines `make lint` (`flake8` + `mypy`),
CLI/config/gameplay checks, and native manual acceptance runs M1–M8.

## Reproduction

Use the project environment after `make install`:

```sh
make lint
make package
```

## Verification coverage

| ID | Case | Expected result | Where handled |
|---|---|---|---|
| A1 | Width 13/14/50/51, height 9/10/50/51 | Independent clamping to width 14..50, height 10..50 | `src/config_loader.py` |
| A2 | Boolean/string dimensions, null/list entries, missing dimensions | Default 15x15; never pass bad types to generator | `src/config_loader.py` |
| A3 | Empty levels / twelve entries | Pad to ten; retain twelve | `src/config_loader.py` |
| A4 | Direct generator sizes outside supported bounds | ValueError before calling package | `src/maze.py` |
| A5 | Real 14x10 maze, seed 42 | Full centered 42 pattern and reproducible cells | `src/maze.py`, `src/grid.py` |
| A6 | Missing, non-`.json`, trailing comma, duplicate JSON keys | Clean exit / ValueError without traceback | `pac-man.py`, `src/config_loader.py` |
| A7 | Twelve scores, spaces-only name, reload, malformed records/file | Top ten preserved; invalid records skipped; no crash on corrupt JSON | `src/highscore.py` |
| A8 | All 121 retained PNGs; all screens; every direction and ghost state | Assets load cleanly; menu wrap and pause update work | `src/ui/`, `src/level.py` |

## Current execution record

Flake8 and required mypy flags pass on all 20 Python source files.
Manual acceptance checks M1–M8 below were verified natively.

## Manual acceptance execution record

| ID | Steps | Expected result | Owner / result |
|---|---|---|---|
| M1 | School PC, Start; move all directions; press P, Resume, Main Menu | Responsive input and correct state transitions | mzoubir / passed |
| M2 | Native 1800x1200 screen: all pages, full name, large scores, HUD | Readable centered layout and no clipping | Both / passed |
| M3 | Let timer expire; lose lives; consume a super pacgum and touch a ghost | Correct loss, temporary safety, ghost score/respawn | mzoubir / passed |
| M4 | Clear levels, final level, restart | Score/lives persist between levels and reset for a new game; victory appears | Both / passed |
| M5 | Toggle C; collide; wait; press K; toggle C off | Invincibility/frozen timer while on; skip enabled only while on | arochd / passed native check |
| M6 | Type/backspace/ten-character limit; save/skip; restart | Correct focus/actions; persisted top ten; spaces-only name rejected | arochd / passed |
| M7 | Unwritable highscore location | No crash; error reported; note current console-only feedback | arochd / passed |
| M8 | Download release on another supported computer, launch with config | Runs without source environment; images and score persistence work | passed |

## Defects / remaining limitations

- Width below14 omitted the 42 pattern: fixed with dimension-specific validation.
- Cleanup could remove computed image paths: retained complete directional/state sets.
- Spec updated to `pacman.spec` bundling `design/sprites/png`, `config.json` and `INSTRUCTIONS.txt`.
- Highscore atomic replacement/retry rollback, rank value and on-screen save-error
  feedback remain open; no fix is claimed by this session.

## Final cleanup verification (2026-12-09)

- PyInstaller completes `pacman.spec` cleanly into `dist/pacman`.
- Bundle contains 121 runtime PNGs and editable `config.json`, plus `INSTRUCTIONS.txt`
  when packaged via `make package`.
- Both source and executable exit 1 cleanly for missing, non-`.json` or malformed
  configs without Python tracebacks.
- Generated build/dist and disposable caches are cleaned via `make clean`.
- Native Linux package (`pacman-linux.zip`) built via `make package`, uploaded as an unlisted free release at https://mzoubir.itch.io/pacman, and verified on a clean environment without the project venv (M1–M8 passed).
