# Risk register

Reviewed 2026-12-12.

| ID | Risk | Likelihood / impact | Mitigation | Owner | Status |
|---|---|---|---|---|---|
| R1 | Maze too narrow omits the 42 pattern | High / high | Clamp width to 14, validate adapter calls, regression check | arochd | Closed |
| R2 | Generator package changes or breaks on reinstall | Medium / high | Keep the wheel unmodified, validate generated cells, reinstall before the defense | Both | Open until the reinstall check is done |
| R3 | Malformed config or file permissions | High / high | Catch read and JSON errors, validate every level entry | arochd | Closed (A1-A6) |
| R4 | Asset cleanup breaks dynamic sprite paths | Medium / high | Keep every direction and state, load all sprites in checks | Both | Closed (A8) |
| R5 | Merge of shared files loses work | Medium / high | Fetch, inspect diff, integrate without force push, run lint | Both | Ongoing practice |
| R6 | Build missing or unusable | High / high | Native build, free unlisted upload, test the downloaded copy | mzoubir | Closed; re-upload after Dec 12 changes pending |
| R7 | Interrupted highscore write | Medium / medium | Temporary file and replace, in-memory rollback | arochd | Open, save writes directly |
| R8 | Large scores or different screen sizes | Medium / medium | Test at 1800x1200 and large scores | Both | Closed (M2) |
| R9 | Frame pauses and collision edge cases | Medium / high | Playtest respawn and frightened timing on the school PC | mzoubir | Closed (M1, M3) |
| R10 | Schedule exceeded | High / high | Prioritize tests, build and release before extras | Both | Occurred, target missed |
| R11 | Insufficient code understanding, AI disclosure | Medium / high | Review each other's modules, recode exercises, agree the README statement | Both | Open |