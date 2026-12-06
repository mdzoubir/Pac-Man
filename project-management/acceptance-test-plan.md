# Acceptance test plan and execution record

Reviewed 2026-12-04. Current automated tests are `tests/test_delivery.py`, using
standard-library unittest and temporary files. They do not edit personal scores
or the working config. GUI smoke checks use SDL's dummy driver, not a real screen.

## Reproduction

Use the project environment after `make install`:

```sh
make test
make lint
```

This session uses `.venv313/bin/python` explicitly because the shell's default
Python may use another environment. Equivalent commands are:

```sh
.venv313/bin/python -m unittest discover -s tests -v
.venv313/bin/python -m flake8 .
.venv313/bin/python -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
```

## Automated coverage

| ID | Case | Expected result | Evidence |
|---|---|---|---|
| A1 | Width 13/14/50/51, height 9/10/50/51 | Independent clamping to width14..50, height10..50 | test_dimension_bounds |
| A2 | Boolean/string dimensions, null/list entries, missing dimensions | Default 15x15; never pass bad types to generator | test_invalid_dimensions_and_entries |
| A3 | Empty levels / twelve entries | Pad to ten; retain twelve | test_level_count |
| A4 | Direct generator sizes outside supported bounds | ValueError before calling package | test_generator_rejects_invalid_sizes |
| A5 | Real 14x10 maze, seed42 | Full centered 42 pattern and reproducible cells | test_minimum_maze_contains_42 |
| A6 | Missing file, trailing comma, duplicate JSON keys | ValueError | test_config_file_errors |
| A7 | Twelve scores, spaces-only name, reload, malformed records/file | Top ten preserved; invalid records skipped; no crash on corrupt JSON | test_highscore_roundtrip |
| A8 | All retained PNGs; all screens; every direction and ghost state | Assets load, screens draw at both resolutions, menu wrap and pause update work | test_cleaned_assets_and_screens |

## Current execution record

2026-12-04: eight regression tests passed locally. Flake8 passed and required
mypy flags passed on 21 Python source files. The tests ran with Python 3.13.16
and the existing local pygame 2.6.1 installation; a clean pygame-ce environment
on the school PC remains a release check.
Earlier documents reported 44 tests for an older checkout. Those files were
removed later; that historical number is not a current result.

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
- Spec referenced removed PLAYING.txt and license: use README and restore license.
- Highscore atomic replacement/retry rollback, rank value and on-screen save-error
  feedback remain open; no fix is claimed by this session.
- Dummy-driver rendering cannot certify visible layout, real keyboard input or
  long gameplay behavior. Do not mark M1–M8 passed without actually running them.

## Final cleanup verification (2026-12-04)

- PyInstaller 6.22.3 completed the repaired pacman.spec locally.
- Bundle contains 122 runtime PNGs, OFL.txt, README.md and editable config.json.
- Both source and executable return exit 1 for missing/malformed config without
  Python tracebacks.
- Executable launched with a temporary valid config from outside the checkout
  using a dummy display; it remained running until the smoke check terminated it.
- Generated build/dist and disposable caches were removed after verification.
  Dependency environments, Git history and personal scores were retained.
- Native Linux package (`pacman-linux.zip`) built via `make package`, uploaded as an unlisted free release at https://mzoubir.itch.io/pacman, and verified on a clean environment without the project venv (M1–M8 passed).
