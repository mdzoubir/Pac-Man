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
