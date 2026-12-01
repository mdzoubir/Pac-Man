# Timeline and planned versus actual work

The original `planning.md` targeted 2026-10-25; Aiman later set a personal target
of October 28 in the planning discussion. Both elapsed before the latest work.
Git history is the evidence for actual dates; exact hours worked were not tracked.

| Phase | Original plan | Actual evidence | Status on 2026-11-23 |
|---|---|---|---|
| Structure and config | Week 1, Sep 26–Oct 2 | Sep 14–17 commits | Implemented; later validation fixes |
| Playable maze | Week 1 | Oct commits, menu work | Implemented |
| Ghosts/HUD | Weeks 2–3 | Oct 28–30 and Nov 13 updates | Implemented with remaining visual checks |
| Full game/end screens | Week 2 | Nov 11 feature commit `72a5afe` | Implemented |
| Merge and config/cheats | Week 3 | Nov 20 merge `4bbba1f` | Implemented |
| Packaging/docs | Week 4 | Current Nov 23 delivery work | In progress |
| Platform deployment/defense | Oct 24–25 | No verified deployment record | Pending |

```mermaid
gantt
    title Actual milestones evidenced by Git (dates, not measured effort)
    dateFormat YYYY-MM-DD
    section Foundation
    Repository structure :milestone, 2026-09-14, 0d
    Config and tooling :milestone, 2026-09-17, 0d
    section Gameplay
    Ghost and duration integration :milestone, 2026-10-28, 0d
    Smooth movement :milestone, 2026-10-30, 0d
    section Application
    End screens and persistence :milestone, 2026-11-11, 0d
    Config and cheat merge :milestone, 2026-11-20, 0d
    section Delivery
    Packaging and documentation review :milestone, 2026-11-23, 0d
```

Remaining sequence: complete local build/checks → confirm author logins and AI
statement → manual peer playtest → free unlisted/private upload → second-machine
verification. No new deadline is invented here.
