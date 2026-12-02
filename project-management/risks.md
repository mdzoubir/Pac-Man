# Risk Analysis & Mitigation

| ID | Risk | Likelihood | Impact | Mitigation Strategy | Current Status / Outcome |
|---|---|---|---|---|---|
| R1 | **External A-Maze-ing package incompatibility or reinstall breakage during defense** | Medium | High | Keep `mazegenerator` unmodified; wrap all calls in `src/maze.py`, validate returned dimensions and cell bitmasks (`0..15`), and raise cleanly on failure. | Mitigated. Wheel integrated unmodified (`mazegenerator-2.1.0-py3-none-any.whl`); 28-maze reachability check passed with 0 isolated cells. |
| R2 | **Modified or malformed `config.json` during defense** | High | High | Strip `#`/`//` comments, validate types strictly (`type(v) is int`), clamp numeric ranges, supply defaults on missing/invalid keys, and reject non-`.json` CLI arguments without tracebacks. | Mitigated. Hardened `pac-man.py` and `src/config_loader.py` (including empty `highscore_filename` guard and supporting `> 10` levels). |
| R3 | **Graphical library fails MLX-equivalence rule** | Medium | High | Isolate all `pygame` imports/calls inside `src/ui/renderer.py`; forbid `pygame.draw`, `pygame.transform`, `pygame.font`, `pygame.time.Clock`, and `pygame.mixer`. | Mitigated and documented in [analysis-and-choices.md](analysis-and-choices.md). |
| R4 | **`pygame` build failure on Python 3.14 during `make install`** | High | High | Use `pygame-ce` in `requirements.txt` (prebuilt wheels for Python 3.14) instead of legacy `pygame==2.6.1`. | Open (`requirements.txt` still lists `pygame==2.6.1`; tracked for Phase 1.1). |
| R5 | **Packaging / PyInstaller build failure or missing Itch.io artifact** | Medium | High | Maintain a working `build.spec` at repo root, bundle `design/sprites/png` with `_MEIPASS` path support, and test standalone execution before submission. | Open (`build.spec` currently empty; tracked for Phase 1.2). |
| R6 | **Corrupt or missing `highscores.json`** | Medium | Medium | Handle `FileNotFoundError`, `JSONDecodeError`, `OSError`, and invalid per-entry types/names gracefully in `src/highscore.py`. | Mitigated for loading; save-error UI feedback tracked for Phase 2.5. |
| R7 | **Ghost AI stuck / visual lag on large mazes** | Medium | Medium | Avoid unreachable `"42"` cells in random targets; keep `dt` clamped (`<= 0.05` s) in `Renderer.show_frame()`. | Partially open (Inky/Clyde `"42"` target & `Entity` step lag tracked in Phase 2.1–2.2). |
| R8 | **Defense "Recode" readiness across teammates** | Medium | High | Enforce modular boundaries (`grid`, `level`, `entities`, `ui`, `config_loader`) and maintain PEP 257 docstrings + strict type annotations. | Mitigated; `Game.run()` refactoring tracked in Phase 4.3. |

---

## Historical local record (2026-11-23)

The following records the earlier delivery session. Its statuses apply to that
session; the current plan above takes precedence where work has since changed.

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
