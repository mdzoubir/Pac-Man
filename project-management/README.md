# Project management evidence

Status reviewed on 2026-12-04. Team: arochd (`arochd`) and mzoubir (`mzoubir`).

This directory records the original plan, subsequent changes and verifiable
results. Commit dates show when code was recorded, not hours worked. Historical
plans and fixes are retained; the current records below supersede their old
status claims. No new deadline or completed deployment is invented.

| Evidence | Document |
|---|---|
| Original scope, task split and October targets | [planning.md](planning.md) |
| Timeline and planned versus actual milestones | [gantt.md](gantt.md) |
| Current work board and progress history | [progress-log.md](progress-log.md) |
| Architecture and implementation tradeoffs | [analysis-and-choices.md](analysis-and-choices.md) |
| Risks, mitigations and owners | [risks.md](risks.md) |
| Ownership, interfaces and collaboration | [team-organization.md](team-organization.md) |
| Reproducible acceptance checks and manual checklist | [acceptance-test-plan.md](acceptance-test-plan.md) |
| Blocking points and merge resolutions | [blockers-and-conflicts.md](blockers-and-conflicts.md) |
| Historical defects and fixes | [fixes-log.md](fixes-log.md) |
| Remaining release steps | [release-checklist.md](release-checklist.md) |

Before each integration: inspect changes, agree on interface changes, run
`make test` and `make lint`, and update this directory with the outcome. Review
remaining work together before release. This is the current process, not a claim
that every historical commit used a branch, pull request or peer approval.
