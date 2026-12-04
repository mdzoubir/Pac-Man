# Progress log and current board

Reviewed 2026-12-04. The timeline in `gantt.md` compares work with the original
October target; the following board describes current implementation status.

| Done in source / local checks | Needs team verification | Still open |
|---|---|---|
| Config defaults, clamping and duplicate-key errors | Real keyboard and visual playtest | Free unlisted release and actual download URL |
| Generator integration, fixed first seed/random later seeds | Long frame/collision behavior on school PC | Downloaded executable on a second machine |
| At least ten levels with dynamic HUD/end-screen count | Both authors review AI-use statement | Atomic highscore save and failed-save retry rollback |
| Cheats C toggle, invincibility/frozen timer, K skip | Understand/recode own modules for defense | Screen feedback for save/name errors; rank value |
| Menu and Screens classes using one renderer | Final example config gameplay settings | Record peer sign-off after actual playtest |
| Two-column leaderboard and dynamic instructions points | Package on intended distribution OS | |
| Width 14..50, height 10..50 and regression checks | | |
| Asset cleanup and repaired package input references | | |

## Evidence history

| Date | Evidence | Change / effect |
|---|---|---|
| Sep 14–20 | `3d69e04`, `4190b4b`, `82e9a2b` | Foundation, config and initial planning |
| Oct 28–30 | `32d20d3`, `f3deff0`, `d672a51` | Movement, ghost targets and interpolation |
| Nov 11 | `72a5afe` | End screens, progression and highscores |
| Nov 20–24 | `4bbba1f`, `d44c78f`, `09cd108` | Cheat decisions, generator integration and instruction update |
| Dec 1–2 | `ba8ea18`, `d9a03d7`, `378b756` | Merge delivery work, scale UI, dynamic values/counts |
| Dec 3 | `d461907`, `28303cd`, `0c81677` | Menu class, Game integration and teammate merge |
| Dec 4 | `f6d9119`, `94a272b` | Screens class and unified image drawing integration |
| Dec 4, current changes | Working tree, pending commit | Width minimum, 359 unused assets removed, license restored, build paths repaired, management evidence consolidated |

The original schedule slipped as external-generator integration, shared-file
merges, UI iteration, validation and delivery work continued. Exact daily hours
and meeting attendance were not recorded. Earlier claims of 44 passing tests
belong to an older checkout; those tests were later removed and are not current
acceptance evidence. The current suite and results are in the acceptance plan.

The local config contains an oversized point value from testing. It is preserved
as the user's edit and must be reviewed before committing or packaging. Normal
release values should be agreed by both teammates.
