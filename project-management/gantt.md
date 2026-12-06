# Timeline: original plan versus actual progress

Reviewed 2026-12-04. The original plan remains in `planning.md`: target end
2026-10-25. arochd also discussed a personal October 28 target. Those dates passed;
work continued into December. There is no agreed replacement deadline recorded.
Actual dates below are Git evidence, not measured effort or retrospective estimates.

| Milestone | Original target | Recorded actual evidence | Current status |
|---|---|---|---|
| Structure/config | Week 1, Sep 26–Oct 2 | Sep 14–20: `3d69e04`, `4190b4b`, `82e9a2b` | Implemented, validation revised later |
| Renderer/grid/playable menu | Week 1 | Sep–Oct: `7f90bc6`, `42f2c57`, `3815dc1` | Integrated |
| Movement/ghosts/HUD | Weeks 1–2 | Oct 28–30: `32d20d3`, `f3deff0`, `d672a51` | Implemented; native playtest pending |
| Pause/end screens/highscores | Week 2 | Nov 11: `72a5afe` | Integrated |
| Cheats/generator/game flow | Week 3 | Nov 20–24: `4bbba1f`, `d44c78f`, `09cd108` | Integrated |
| Delivery documentation/package | Week 4, Oct 17–23 | Nov–Dec integration, `378b756` | Spec exists; release still pending |
| UI scale/config instructions | Beyond original target | Dec 2: `d9a03d7` | Verified at 1800x1200 |
| Menu/screens OOP | Beyond original target | Dec 3–4: `d461907`, `28303cd`, `f6d9119` | Integrated |
| Minimum maze width/asset cleanup/evidence | Beyond original target | Dec 4 working-tree review; commit pending | Regression checks recorded in acceptance plan |
| Downloadable free release | Before original submission | Dec 6: uploaded `pacman-linux.zip` to https://mzoubir.itch.io/pacman and verified downloaded build | Completed |

```mermaid
gantt
    title Actual recorded milestones (not hours worked)
    dateFormat YYYY-MM-DD
    section Foundation
    Skeleton and planning :milestone, 2026-09-14, 0d
    Config loading :milestone, 2026-09-17, 0d
    section Gameplay
    Movement and collision work :milestone, 2026-10-28, 0d
    Smooth ghost movement :milestone, 2026-10-30, 0d
    End screens and highscores :milestone, 2026-11-11, 0d
    Cheats and integration :milestone, 2026-11-20, 0d
    section Delivery
    Large-screen UI :milestone, 2026-12-02, 0d
    Menu and screens classes :milestone, 2026-12-04, 0d
    Width and cleanup review :milestone, 2026-12-04, 0d
```

Status: Automated regression checks, native playtesting (M1–M8), Linux packaging (make package), unlisted Itch.io upload ([https://mzoubir.itch.io/pacman](https://mzoubir.itch.io/pacman)), and downloaded-build verification are complete.
