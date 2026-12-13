# Blocking points, fixes and conflicts

Reviewed 2026-12-12. Exact time lost was not recorded.

| Point | Effect | Resolution | Evidence |
|---|---|---|---|
| Maze package not wired at first | Game used a fake maze | Adapter calls the assigned wheel with perfect=False and validates the result | `src/maze.py`, `d44c78f` |
| Config key `level` vs `levels` | Level list ignored | `levels` everywhere, entries validated, padded to ten | `src/config_loader.py` |
| Shared Game, HUD and renderer edits | Merge conflicts, incompatible calls | Keep both sides, update callers, check after merging | `ba8ea18`, `0c81677`, `68c25b9` |
| Separate image drawing APIs | Menu calls broke after a renderer change | One `draw_image` with size and centering | `94a272b` |
| Different screen sizes | Clipped window or HUD | Scaled artwork and panels, 1800x1200 default | `d9a03d7` |
| Width 10 accepted, 42 missing | Required pattern absent | Minimum width 14 and height 10 at config and adapter | `src/config_loader.py`, `src/maze.py` |
| Cleanup removed inputs the spec used | Build could not find files | `pacman.spec` bundles sprites, config and instructions | `pacman.spec` |
| Instructions screen listed keys the game lacks (WASD, ESC pause, F1-F6) | Reviewer would think the game broken | Image changed to arrows, P, C and K | Nov 24 |
| `game.py` was one long loop | Hard to read and explain | Split into small methods per state | Nov 26 |
| `fill` has no MLX equivalent | Possible equivalence objection | Solid images built pixel by pixel | `src/ui/renderer.py`, Dec 12 |
| RANK label without a value | Looked unfinished | Row removed, panel shortened | `src/ui/screens.py`, Dec 12 |
| Release account and URL missing at first | Deployment unverified | Built, uploaded and verified; see acceptance-test-plan.md | Dec 6 |
| October target missed | Work continued into December | Actual dates recorded in timeline-and-progress.md | |

## Conflict handling

Game owns state, Menu owns its cursor and pages, Screens draws pause and end
panels, Level owns gameplay, Renderer owns drawing. When an interface changes,
agree first, update every caller and run `make lint`. Automatic merging is not
peer approval, so each teammate reads the other's changes.