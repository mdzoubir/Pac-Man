# Timeline and progress

Reviewed 2026-12-12.

## Original plan

Start 2026-09-20, plan written 2026-09-25, target end 2026-10-25.
arochd owns everything around the maze (config, generator, game flow, menus,
highscores, cheats, packaging). mzoubir owns everything inside the maze (grid,
level, entities, renderer, HUD). Details: team-organization.md.

## Plan versus actual

Actual dates come from Git, not from hours worked.

| Milestone | Original target | Actual | Status |
|---|---|---|---|
| Structure and config | Sep 26 - Oct 2 | Sep 14-20 | Done, validation revised later |
| Renderer, grid, playable menu | Sep 26 - Oct 2 | Sep - Oct | Done |
| Movement, ghosts, HUD | Oct 3 - 9 | Oct 28-30 | Done |
| Pause, end screens, highscores | Oct 3 - 9 | Nov 11 | Done |
| Cheats, generator, game flow | Oct 10 - 16 | Nov 20-24 | Done |
| Documents and package | Oct 17 - 23 | Nov - Dec | Done |
| UI scale, config-driven instructions | after target | Dec 2 | Done, checked at 1800x1200 |
| Menu and Screens classes | after target | Dec 3-4 | Done |
| Minimum maze width, asset cleanup | after target | Dec 4 | Done |
| Free release on itch.io | before submission | Dec 6 | Done |
| Renderer without fill, RANK row removed | after target | Dec 12 | Done |

```mermaid
gantt
    title Recorded milestones (not hours worked)
    dateFormat YYYY-MM-DD
    section Foundation
    Skeleton and planning :milestone, 2026-09-14, 0d
    Config loading :milestone, 2026-09-17, 0d
    section Gameplay
    Movement and collision :milestone, 2026-10-28, 0d
    Smooth ghost movement :milestone, 2026-10-30, 0d
    End screens and highscores :milestone, 2026-11-11, 0d
    Cheats and integration :milestone, 2026-11-20, 0d
    section Delivery
    Large-screen UI :milestone, 2026-12-02, 0d
    Menu and screens classes :milestone, 2026-12-04, 0d
    Width and cleanup :milestone, 2026-12-04, 0d
    itch.io release :milestone, 2026-12-06, 0d
    Renderer and end screen cleanup :milestone, 2026-12-12, 0d
```

## Current status

Done: all mandatory features, native playtest (M1-M8), Linux package, itch.io
release. Results are in acceptance-test-plan.md.

Open:
- Atomic highscore file replacement (in-memory rollback already implemented).
- On-screen message when saving a score fails (currently console only).
- [ ] Rebuild with `make package` and re-upload after the 2026-12-12 changes.

## Why the target was missed

The 2026-10-25 target passed. Time went to integrating the external maze
generator, merging shared files, iterating on the UI, tightening config
validation and packaging. Work finished in early December.