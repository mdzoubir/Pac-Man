# Blocking points, conflicts and resolutions

Reviewed 2026-12-04. This is a technical history supported by source, Git and the
working sessions; exact time lost and meeting notes were not recorded.

| Point | Effect | Resolution / current position | Evidence |
|---|---|---|---|
| External maze package not wired initially | Gameplay used a fake maze | Adapter now calls the assigned wheel with perfect=False and validates results | `src/maze.py`, `d44c78f` |
| Parser key drift: level vs levels | Config list ignored or mismatched | Use levels consistently, validate entries and pad to at least ten | `src/config_loader.py`, historical fixes log |
| Shared Game/HUD/renderer edits | Merge conflicts and incompatible calls | Preserve both sides, update interfaces and check after merging | `ba8ea18`, `0c81677`, `68c25b9` |
| Separate square/UI image drawing APIs | Menu calls broke after renderer change | Unified draw_image supports width/height and optional centering | `94a272b`, current Menu/Screens and MazeView |
| Different computer window sizes | Small UI or clipped window/HUD | Scale artwork and panels; default1800x1200 for school PC, smaller constructor size for laptop tests | `d9a03d7`, UI tests |
| Width10 accepted, generator omitted 42 | Missing required pattern | Min width14 and height10 checked at config/adapter boundaries | Current regression tests |
| Cleanup removed inputs referenced by spec | Build could not find license/PLAYING | Replaced old spec with `pacman.spec` bundling `design/sprites/png`, `config.json` and `INSTRUCTIONS.txt` | Current `pacman.spec` |
| Documentation contained stale completed/pending claims | Submission evidence inconsistent | Keep historical plan/fixes; consolidate current dated evidence | Current management directory |
| Release project/account and URL not supplied | Deployment initially unverified | Built Linux package via make package and uploaded free unlisted release to [https://mzoubir.itch.io/pacman](https://mzoubir.itch.io/pacman); downloaded copy verified | release-checklist.md |
| Original October target missed | Extra work continued into December | Record actual dates openly and prioritize release sequence | gantt.md |

## Conflict-handling rule

Game owns application state; Menu owns its cursor and pages; Screens draws pause
and end panels; Level owns gameplay; Renderer owns graphics primitives. Agree
when an interface changes, update every caller, run test/lint checks, and preserve
teammate commits through normal integration. Automatic merging is not peer approval.

## Release verification status

All release blockers are resolved: native playtesting passed (M1–M8), `pacman-linux.zip` was built with `make package`, uploaded as a free unlisted release at [https://mzoubir.itch.io/pacman](https://mzoubir.itch.io/pacman), and verified by downloading and running it outside the source checkout.
