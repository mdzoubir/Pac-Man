# Risk register

Reviewed 2026-12-04. Owners are responsible for the next check, not a claim that
all risks have been eliminated. Impact and likelihood are qualitative.

| ID | Risk | Likelihood / impact | Mitigation / next action | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Maze too narrow omits 42 | High / high | Clamp width to 14; validate direct adapter calls; test minimum pattern | arochd | Covered by regression checks |
| R2 | Generator API or dependency changes | Medium / high | Keep assigned wheel unchanged and validate generated dimensions/cells | Both | Local integration tested; clean target install pending |
| R3 | Malformed config/file permissions | High / high | Catch read/JSON failures; validate every level entry and numeric type/bounds | arochd | Automated checks; CLI error check recorded in acceptance plan |
| R4 | Asset cleanup breaks dynamic paths | Medium / high | Enumerate directions/states and both glyph shades; load retained images and draw all screens | Both | Automated smoke checks |
| R5 | Shared-file merge loses work | Medium / high | Fetch, inspect diff, integrate without force push, rerun checks | Both | Ongoing process |
| R6 | Unpublished/unusable build | High / high | Repair spec paths; native build, upload free unlisted project, test downloaded copy | mzoubir | Closed: built pacman-linux.zip, uploaded unlisted release to https://mzoubir.itch.io/pacman, and verified downloaded copy |
| R7 | Interrupted highscore write / duplicate retry | Medium / medium | Temporary-file replacement plus in-memory rollback on failed save | arochd | Deferred; current save writes directly |
| R8 | Huge scores or differing display sizes | Medium / medium | Test UI at 1200x800/1800x1200; inspect extreme score widths | Both | Verified: native 1800x1200 layout and large score widths passed manual check (M2) |
| R9 | Long frame or collision edge cases | Medium / high | Playtest frame pauses, respawns, frightened/respawn timing on school PC | mzoubir | Verified: native playtest passed on school PC (M1, M3) |
| R10 | Schedule already exceeded | High / high | Prioritize acceptance/build/release before optional art; agree remaining schedule | Both | Original October target missed |
| R11 | Insufficient code understanding / AI disclosure | Medium / high | Review own modules and teammate interfaces; recode exercises; approve README disclosure | Both | In progress; no personal readiness asserted |
| R12 | Stale evidence misrepresents submission | Medium / high | Date current documents, retain original plan, mark pending release/manual checks | Both | Current evidence consolidated |

Open risks are not hidden by passing lint or rendering checks. See the release
checklist for the remaining submission steps.
