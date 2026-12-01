# Risks and blocking points

| Risk | Impact | Mitigation / next action | Owner | Status |
|---|---|---|---|---|
| Build not published | Mandatory deployment absent | Upload tested free unlisted/private archive; verify actual URL | Aiman | Pending account/project |
| Native OS/CPU mismatch | Download will not launch | Label build platform; build separately on each target OS | Aiman | Target build pending |
| Highscore write interruption | Existing file can be lost | Atomic temporary-file replacement and in-memory rollback | Aiman | Deferred TODO |
| Relative save path inside app | Packaged scores cannot be written | Use a writable working directory or absolute highscore path | Aiman | Documented; test target distribution |
| Duplicate config keys | Silent overrides | Reject duplicates at every JSON object depth | Aiman | Implemented; regression test |
| Generator reinstall | Interface/dependency mismatch | Ship assigned wheel unchanged; use size/perfect API; clean install check | Both | Generator tests available |
| Invalid config/file | Defense crash or wrong defaults | Type/range/default tests, invalid JSON and missing-file errors | Aiman | Automated checks |
| UI disagrees with implementation | Reviewers use wrong keys | Update static instruction image or clearly surface current C/K controls | Both | Image follow-up pending |
| Score width/window scaling | Text clipped | Test large scores and smaller displays; reduce font scale when needed | Both | Follow-up |
| Schedule overrun | Delivery tasks incomplete | Prioritize build/docs/manual acceptance ahead of visual extras | Both | Original deadline missed |
| Unconfirmed identities/AI statement | README not submission-ready | Confirm 42 logins and both authors' actual AI use | Both | Awaiting confirmation |

Merge conflicts were handled locally; a successful test run is not evidence of
an independent peer review. Acceptance results distinguish automated checks from
manual tasks still awaiting Zoubir.
