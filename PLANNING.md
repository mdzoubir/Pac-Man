# Pac-Man — 30-Day Project Plan (2 people)

**Team:** 2 developers, **A** and **B**.
**Sprints:** 13 sprints of 2–3 days, 30 days total.
**Structure of every sprint:** an **A** block, a **B** block, and a **SHARED** block you do together at the keyboard.
**Rule:** every sprint ends with a merge to `dev`, a green `make lint`, and a dated entry in `project-management/progress-log.md`.

---

## 0. Roles

| | Role | Owns |
|---|---|---|
| **A** | Systems & Data | Config loader, CLI, A-Maze-ing integration, level generation & entity placement, highscore system, menus/screens, Makefile & lint tooling, packaging & deployment, architecture docs |
| **B** | Gameplay & Rendering | Entity model, player, ghost AI, collisions, scoring, game loop & state machine, renderer, HUD, cheat mode, acceptance test plan |

The split follows the *data flow*: A owns everything that goes **into** a level (config → maze → placement → persistence) and the menus that wrap the game; B owns everything that happens **inside** a level and how it's drawn.

**Ownership is responsibility, not exclusivity.** Sprint 10 is a deliberate swap where each of you works in the other's code. At defense you will both be asked about all of it.

---

## 1. Working agreement (settle this on Day 1)

**Pairing protocol** — the SHARED blocks are real pair programming, not two people in the same room.
- One driver (types), one navigator (reads, questions, catches bugs). Swap every 25 minutes.
- Pair on: the architecture contract, every integration, every debugging session longer than 30 minutes, and all of Sprints 7, 10 and 12.
- Don't pair on: routine implementation inside your own module. That's wasted time for a 2-person team.

**Branching**
- `main` — always working, always lint-clean.
- `dev` — integration branch.
- `feat/config-loader`, `feat/ghost-ai`, `fix/pause-timer`.
- No push to `main` without the other person reading the diff. With two people, code review is the only quality net you have.

**Definition of Done** — five conditions, all required:
1. Works, manually tested.
2. `make lint` passes (flake8 + mypy with the subject's exact flags).
3. Type hints on every signature, PEP 257 docstring on every function and class.
4. No path through the code raises an unhandled exception.
5. The other person has read it and can explain it back.

**Daily** — 10-minute standup, morning. What I did / what I'll do / what's blocking me. Blockers go into `project-management/risks.md` the same day.

**The interface rule** — before either of you writes a module the other will call, you agree on its function signatures together and commit them as empty stubs with type hints and docstrings. Then you both code against a contract instead of a moving target. This is what keeps a 2-person team from constantly blocking each other.

---

## 2. Repository structure

Build this on Day 1. Owner marked per file.

```
pacman/
├── pac-man.py                 # A — entry point, exact filename, no flexibility
├── Makefile                   # A
├── README.md                  # shared
├── .gitignore                 # A
├── requirements.txt           # A
├── config.json                # A — example config, commented
├── build.spec                 # A — packaging spec, must be at repo root
├── src/
│   ├── __init__.py
│   ├── constants.py           # shared — enums, tile codes, colors, key bindings
│   ├── config_loader.py       # A
│   ├── maze.py                # A — wrapper over the assigned A-Maze-ing package
│   ├── level.py               # A — grid + placement + pellet layout + timer state
│   ├── highscore.py           # A
│   ├── entities/
│   │   ├── __init__.py
│   │   ├── entity.py          # B — base: grid pos, direction, move()
│   │   ├── player.py          # B
│   │   ├── ghost.py           # B
│   │   └── pacgum.py          # B
│   ├── game.py                # B — state machine + main loop
│   ├── cheat.py               # B
│   └── ui/
│       ├── __init__.py
│       ├── renderer.py        # B — the ONLY file that imports the graphics library
│       ├── hud.py             # B
│       ├── menu.py            # A — main menu + highscore view + instructions
│       └── screens.py         # A — pause, game over, victory, name entry
├── assets/                    # shared
├── tests/                     # shared
└── project-management/
    ├── gantt.md               # A
    ├── kanban-export/         # shared
    ├── progress-log.md        # shared, updated every sprint
    ├── risks.md               # shared
    ├── team-organization.md   # B
    ├── acceptance-test-plan.md# B
    └── analysis-and-choices.md# A
```

**Architectural rule:** only `renderer.py` touches the graphics library. Everything else works in grid coordinates and plain data. One file to audit for the "MLX-equivalent" constraint, and your game logic stays testable without opening a window.

---

## SPRINT 0 — Days 1–2 — Foundation

**Goal:** correct-but-empty repo, tooling green, A-Maze-ing package in hand, contracts agreed.

**SHARED (do this first, together, ~3 hours)**
- Agree the graphics library. Pygame is the standard safe pick — but write down the mapping from every pygame function you plan to use to its MLX equivalent. You will be asked to justify this.
- Write `src/constants.py` together: `Tile` enum (WALL, CORRIDOR), `Direction` enum, `GameState` enum, key bindings, colors, tile size.
- Write the **interface contract**: empty stubs with full type hints and docstrings for `config_loader.load_config()`, `maze.generate_maze()`, `level.Level`, `highscore.HighscoreTable`, `renderer.Renderer`, `game.Game`. Commit them. Neither of you changes a signature afterwards without telling the other.
- Obtain, install and read the **assigned A-Maze-ing package**. Write its public API into `analysis-and-choices.md`.

**A — Tooling**
- Init repo, build the full tree above with `__init__.py` files.
- `.gitignore`: `__pycache__/`, `.mypy_cache/`, `venv/`, `*.pyc`, `dist/`, `build/`, `highscores.json`.
- `Makefile` with all six rules:
  - `install` — dependencies via pip/uv into a venv
  - `run` — `python3 pac-man.py config.json`
  - `debug` — same under `pdb`
  - `clean` — remove `__pycache__`, `.mypy_cache`, build artifacts
  - `lint` — `flake8 .` then `mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs`
  - `lint-strict` — `flake8 .` and `mypy . --strict`
- A `pac-man.py` that just prints a banner — prove `make run` and `make lint` pass on an empty project.
- `requirements.txt`, venv instructions.

**B — Project management setup**
- Create the Kanban board (GitHub Projects or Trello) and load it with every task in this document as a card, tagged by sprint and owner.
- `project-management/gantt.md` — this 30-day timeline as a table.
- `project-management/team-organization.md` — roles, decision process, what happens when you disagree.
- Start `project-management/risks.md` with the register in §4.
- README skeleton with all required headers and the exact italicized first line.

**Exit criteria:** `make lint` and `make run` both succeed. Kanban populated. A-Maze-ing installed and documented. Stubs committed.

> **Highest-priority action of the whole project:** get the A-Maze-ing package on Day 1. If you don't have it by end of Day 2, escalate immediately — it blocks Sprint 2 onward and it is the single biggest schedule risk you have.

---

## SPRINT 1 — Days 3–4 — Config, CLI & Render Bootstrap

**Goal:** `python3 pac-man.py config.json` loads a validated config and a window opens. Nothing can produce a traceback.

**A — `config_loader.py`**
- `strip_comments(text: str) -> str` — drop lines whose first non-whitespace character is `#`. Optionally `//` and `/* */` too. Careful: do not strip a `#` that appears inside a JSON string value.
- `DEFAULTS` — the single source of truth: `highscore_filename`, `levels`, `width`, `height`, `lives: 3`, `pacgum: 42`, `points_per_pacgum: 10`, `points_per_super_pacgum: 50`, `points_per_ghost: 200`, `seed: 42`, `level_max_time: 90`.
- A validation table per key — expected type, min, max, default. Behavior: missing → default + log; wrong type → default + log; out of range → **clamp** + log; unknown key → silently ignore.
- `load_config(path: str) -> Config` returning a typed dataclass, file read inside a context manager.
- Clean handling of: file not found, permission denied, not valid JSON, not a `.json` file.

**A — `pac-man.py`**
- Exactly one argument. Zero or two+ → usage message, exit 1, no traceback.
- A last-resort top-level `try/except` so nothing ever escapes to the console as a stack trace.

**B — `renderer.py` bootstrap**
- Open a window, fixed frame-rate loop, clear/present, close cleanly on quit.
- Implement the contract: `draw_tile`, `draw_sprite`, `draw_text`, `clear`, `present`, `tile_size_for(grid)`.
- Nothing outside this file imports the graphics library.

**B — `Grid`**
- In `level.py` (A's file, B writes this one class — coordinate on the stub): `is_wall(x, y)`, `neighbors(x, y)`, `center()`, `corners()`, bounds-checked so it can never raise `IndexError`.
- Unit tests for grid navigation in `tests/`.

**SHARED (end of Day 4)** — merge, run together, confirm a window opens driven by a parsed config. Start filling `acceptance-test-plan.md` with the config error cases you already handle.

---

## SPRINT 2 — Days 5–6 — Maze Integration

**Goal:** a real maze from the assigned package, converted to your grid, drawn on screen with entities and pellets placed.

**A — `maze.py` adapter**
- `generate_maze(width, height, seed=None) -> Grid` calling the assigned package with **`PERFECT = False`** — a perfect maze has no loops and is unplayable as Pac-Man.
- Translate their output into your `Grid`. Adapt to their format; never modify their package.
- Wrap in try/except: generator raises, returns malformed data, or is given impossible dimensions → clear message, clean exit or fallback.
- Level 1 uses the config seed; levels 2+ use a random seed.
- `validate_maze(grid)` sanity check: has corridors, center reachable, all four corners reachable.

**A — Placement in `level.py`**
- Player at maze center — nearest corridor cell if the exact center is a wall.
- 4 ghosts, one per corner — nearest corridor cell to each corner.
- Pacgums in most corridors; 4 super-pacgums at the 4 corners. Honor the `pacgum` count from config.

**B — Maze rendering**
- Draw walls and corridors from the `Grid`; placeholder shapes for player, ghosts, pacgums, super-pacgums.
- Compute tile size from window size so any maze dimension fits on screen.

**SHARED** — verify determinism together: same seed → identical maze, every run. Confirm no maze can generate with an unreachable corner or a walled-in player.

**Exit criteria:** running the program shows a generated maze, dots, four cornered ghosts and a centered player.

---

## SPRINT 3 — Days 7–9 — Player, Scoring & Highscore

**Goal:** a controllable Pac-Man that eats, and a persistent top-10 table.

**B — `player.py`**
- Grid movement with a **buffered next direction**: the player presses a turn slightly before the junction and it applies when it becomes legal. This is the single thing that makes the controls feel correct.
- Wall collision — can never enter a wall tile.
- Arrow keys **and** WASD.
- 3 lives from config, `lose_life()`, respawn at maze center, `is_game_over`.
- Pellet consumption: pacgum → `points_per_pacgum`; super-pacgum → `points_per_super_pacgum` plus a power-mode flag with a timer.

**B — Scoring & HUD**
- `Score` class, monotonic — it can only increase. Guard against negative deltas.
- HUD bar: score, lives, level, remaining time. Always visible during gameplay.

**A — `highscore.py`**
- Persistent JSON at the path from config.
- `load()` — missing file → empty list; corrupt JSON → empty list + log; malformed entries → dropped. Never raises.
- `save()` — atomic write (temp file then replace) so a crash mid-save can't corrupt the table.
- `validate_name(name) -> str` — max 10 characters, alphanumeric and spaces only.
- `add_score(name, score)` — non-negative integers only, keeps the **top 10**, sorted descending.

**A — Sprites**
- Player sprite with mouth animation per direction; 4 visually distinct ghosts; pellet and power-pellet art.

**SHARED (Day 9)** — integrate: drive Pac-Man around eating dots with the score climbing in the HUD. Write highscore file-corruption tests together.

---

## SPRINT 4 — Days 10–11 — Ghosts

**Goal:** four ghosts that hunt, flee, die and return.

**B — `ghost.py`**
- Autonomous movement, corridors only, no instant 180° reversal mid-corridor (reserve reversal for mode changes).
- **Chase** — step to the neighbor tile minimizing distance to the player. BFS on the grid is accurate and easy to explain at defense; Manhattan distance is the cheap fallback. Give the four different targets so they don't stack: one targets the player's tile, one targets 4 tiles ahead of the player, one mixes the two, one wanders when far and chases when close. That mirrors Blinky/Pinky/Inky/Clyde and is a strong defense talking point.
- **Frightened** — after a super-pacgum, all ghosts become edible for a configurable duration and move *away* from the player. Blue, with a blink warning in the final ~2 seconds.
- **Eaten** — scores `points_per_ghost`, ghost vanishes and respawns at its own corner after a delay (5–10s, from config).
- **Collision** — a non-edible ghost touching the player costs a life, respawns the player at center, with a short invulnerability window so you don't lose three lives in three frames.

**A — Config extension & ghost visuals**
- Add and validate: `super_pacgum_duration`, `ghost_respawn_delay`, `ghost_speed`, `player_speed`, level count. Update the `DEFAULTS` table **and** the README Configuration section in the same commit.
- Ghost rendering states: normal colors, frightened blue, blinking warning, eyes-only "returning home" if you implement it.

**SHARED** — tune chase difficulty together. A pure-BFS ghost is brutally hard; you'll need a speed differential or a small random factor to make it playable.

---

## SPRINT 5 — Days 12–14 — Game Loop & All Screens

**Goal:** the full flow from menu to game over, wired end to end. This is the biggest sprint — 3 days.

**B — `game.py` state machine**
- Explicit states: `MAIN_MENU → PLAYING ⇄ PAUSED → LEVEL_COMPLETE → PLAYING … → GAME_OVER / VICTORY → NAME_ENTRY → MAIN_MENU`.
- Fixed-timestep loop: input → update → collisions → win/lose check → render.
- **Level complete** when all pacgums are eaten → next level, new random maze, score and lives carried over.
- **Victory** when all levels are done (at least 10).
- **Game over** at zero lives.
- **Timer** — `level_max_time` counts down; on expiry, restart the current level (whatever you choose, document it in the README).
- **Pause/resume** — and pausing must not consume level time.

**A — Level sequencing & screens**
- Level factory: level 1 fixed seed, levels 2+ random. Optional difficulty ramp (faster ghosts, shorter power mode) — document it if you add it.
- `menu.py`: main menu with Start Game / View Highscores / Instructions / Exit, with the top-10 table displayed.
- `screens.py`: pause menu (Resume / Return to main menu), game over screen (final score + name prompt), victory screen (final score + congratulations + name prompt).
- Name entry widget: typed input enforcing the 10-char alphanumeric-plus-space rule at the keystroke level.

**SHARED (Day 14)** — play a complete game together: menu → 2 levels → death → name entry → highscore table → menu, without touching the terminal once. Fix whatever breaks.

---

## SPRINT 6 — Days 15–16 — Cheat Mode & Integration Freeze

**Goal:** reviewers can exercise every feature in five minutes; everything is merged and lint-clean.

**B — `cheat.py`**
- Activation via key or config flag. Make it discoverable: "CHEATS ON" in the HUD, key list on the instructions screen.
- Implement all of these — the subject requires the cheat mode to *genuinely* help a reviewer:
  - Invincibility toggle
  - Level skip (instant level win)
  - Ghost freeze
  - Add a life
  - Speed boost
  - Strongly recommended extras: jump to level N, eat all pellets, add score, ghost-target debug overlay
- Every cheat must be safe to press in any state at any time.

**A — Documentation catch-up**
- Write the README **Configuration** and **Maze Generation** sections now, while the details are fresh.
- Update `progress-log.md` with planned-vs-actual for Sprints 0–6, honestly.

**SHARED — integration freeze, Day 16, all day**
- Merge everything to `dev`, then `main`.
- Full `make lint` pass. Fix every flake8 and mypy error today — this debt compounds viciously if you let it run.
- Play the whole game together. Log every bug as a Kanban card.
- Tag `v0.1-playable`.

**Exit criteria:** a tag on `main` that a stranger could clone and play.

---

## SPRINT 7 — Days 17–19 — Robustness Hardening

**Goal:** make it impossible to crash. This is a hard gate: *"If your program crashes due to unhandled exceptions during the review, it will be considered non-functional."* 3 days, mostly paired.

**SHARED — the adversarial config suite (Day 17)**
Build `tests/configs/` with ~15 hostile files and run every one:
empty file · `{}` · non-JSON garbage · comments on every line · comment characters inside string values · `lives: -1` · `width: 0` · `width: 99999` · string where an int is expected · `null` values · duplicate keys · unknown keys · unwritable `highscore_filename` path · `level_max_time: -5` · `pacgum: 99999` · a levels array that is empty.

Every one must yield a clear message and either a running game or a clean exit. Record results in `acceptance-test-plan.md`.

> The config **will** be changed during your defense. Assume they are actively trying to break you.

**B — Gameplay edge cases (Day 18)**
Maze with no valid center corridor · a corner that is a wall · player and ghost swapping tiles in one frame (the classic pass-through bug) · dying on the last pellet · pausing mid power-mode · eating two ghosts in one frame · a level generated with zero pacgums · time expiring at the same instant as the last pellet.

**A — UI & persistence edge cases (Day 18)**
Window minimize/resize · empty name submitted · name of exactly 10 characters · pasted or non-ASCII input · empty highscore list rendered in the menu · highscore file deleted while the game runs · level 10+ displayed in the HUD · ESC spammed between states.

**SHARED (Day 19)** — one hour of deliberate abuse, both of you, trying to break it. Zero tracebacks allowed. Then fix everything you found.

---

## SPRINT 8 — Days 20–21 — Packaging & Deployment

**Goal:** a downloadable, working build on a public platform.

**A — Build**
- PyInstaller (or similar) spec file at the **repository root**, as required.
- Bundle assets and a default config. Frozen apps break on resource paths constantly — resolve paths relative to the executable, never the working directory.
- Test the built binary on a machine with no project venv active.
- Document the build command in the README; you may be asked to regenerate the package live during peer review.

**A — Publish**
- Itch.io is far easier than Steam here: free, unlisted/private build.
- Upload with minimal in-package instructions: controls, options, config usage, cheat keys. Include a `README.txt` inside the package itself.
- Put the download link in the README Instructions section.

**B — Balance pass**
- Play levels 1 through 10 for real, repeatedly. Tune player/ghost speeds, power-mode duration, pellet density and the 90-second timer until the game is winnable but not trivial.
- Record every tuning decision and the reasoning in `analysis-and-choices.md`.

**SHARED** — A downloads and plays B's tuned build from the platform on a clean machine. If it doesn't run, that's the sprint's real work.

---

## SPRINT 9 — Days 22–24 — Documentation

**Goal:** every document the subject demands, written honestly. 3 days.

**A — README.md** (every section below is explicitly required)
- First line, italicized, verbatim: `*This project has been created as part of the 42 curriculum by <login1>, <login2>.*`
- **Description** — goal and brief overview.
- **Instructions** — install, run (`python3 pac-man.py config.json`), Makefile rules, controls, platform download link.
- **Resources** — documentation, articles, tutorials used, **plus a precise account of how AI was used: which tasks, which parts of the project.** Be specific and truthful; vague answers here are noticed and penalized.
- **Configuration** — every key: type, default, valid range, clamping behavior, comment syntax supported.
- **Highscore** — how it works **and why you designed it that way**. The "why" is explicitly requested.
- **Maze Generation** — which A-Maze-ing package you were assigned, how you call it, why `PERFECT = False`, how you adapt their format, how you handle its failures.
- **Implementation** — technical summary.
- **General Software Architecture** — modules, classes, relationships. Add a Mermaid diagram; it renders natively on GitHub.
- **Project Management** — brief overview plus a link to `project-management/`.
- English only.

**A — Architecture artifacts**
- Module/class diagram and the data flow: `config.json` → `Config` → `maze` → `Level` → entities → `Renderer`.
- The graphics-library-to-MLX function mapping from Sprint 0, written up properly.

**B — `acceptance-test-plan.md`**
- A table: feature → how tested → result → bugs found → fix commit. Cover every bullet of the subject: config, maze, player, ghosts, pellets, cheat mode, scoring, progression, UI, highscore, packaging.

**SHARED — finish `project-management/`**
- `progress-log.md` — planned vs. actual for all sprints, with honest slippage. Do not fabricate; graders can read your commit dates.
- `risks.md` — risks, likelihood, impact, mitigation, and which ones actually materialized.
- `team-organization.md` — who did what, how decisions were made, how disagreements were resolved.
- Blocking-points summary.
- Export the Kanban board (screenshots or CSV) into `kanban-export/`.

**Exit criteria:** hand the README to someone outside the team. They install and run the game without asking you anything.

---

## SPRINT 10 — Days 25–26 — The Swap

**Goal:** neither of you owns a black box. No new features this sprint — resist the temptation.

**The swap (this is the point of the sprint)**
- **A implements a small feature inside B's code**: e.g. add a fifth ghost behavior, or a death animation, or an on-screen level-transition banner.
- **B implements a small feature inside A's code**: e.g. a new config key with full validation, or a highscore entry that also stores the level reached.
- Each of you then *presents the other's* architecture: A explains the game loop and ghost AI; B explains config validation and maze integration. Wherever someone stumbles, the owner gives a walkthrough and the code gets better comments.

**Recode drills** — the subject warns about a live modification request during evaluation. Timed, 10 minutes each, alternating who does them:
- "Change the pacgum score from 10 to 25 via config only."
- "Add a `ghost_count` config key and honor it."
- "Make the timer freeze instead of restarting the level at zero."
- "Add a field to the highscore storing the level reached."
- "Change ghost chase to pure random movement."
- "Display the date next to each highscore entry."
- "Make super-pacgums worth double on levels above 5."

**Clean-environment rehearsal**
- Fresh venv, reinstall the **A-Maze-ing package from scratch** — it will be reinstalled during your peer review. If your loader broke, fix it now, not on Day 30.

**Deliverable** — each of you writes a one-page cheat sheet for the modules you *don't* own.

---

## SPRINT 11 — Days 27–28 — Compliance & Polish

**Goal:** close every remaining gap against the PDF.

**A — Compliance audit, line by line against the subject**
- Python 3.10+ confirmed. `flake8 .` clean. `mypy` with the exact six flags clean. Try `make lint-strict` and fix what's reasonable.
- Every function: type hints plus PEP 257 docstring. No exceptions.
- All file access through context managers.
- All six Makefile rules work from a clean checkout.
- `.gitignore` correct — no `__pycache__`, no `venv`, no build artifacts in git.
- Entry point filename is exactly `pac-man.py`.
- Packaging spec is at the repo root.

**B — Gameplay & visual verification**
- Score never decreases. Lives, level counter and timer all correct. Timer accurate across pause. Highscore survives a restart. Both the win path and the lose path reach name entry and return to the menu.
- At least 10 levels reachable and completable (use the level-skip cheat to verify all of them).
- Consistent fonts and colors, readable HUD, no placeholder art left, sensible instructions screen.
- Only if everything mandatory is perfect: sound effects, a start countdown, a death animation.

**SHARED (end of Day 28)** — **code freeze.** From here, bugfixes only, and only for bugs that break a graded requirement.

---

## SPRINT 12 — Days 29–30 — Mock Defense & Submission

**Day 29 — run the real evaluation on yourselves.** One of you plays evaluator, the other defends; then swap.

1. Clone the repo fresh into a new directory.
2. Fresh venv, `make install`.
3. Reinstall the assigned A-Maze-ing package from source.
4. `make lint` — must be clean.
5. Launch with a config **the defender has never seen**, written by the evaluator, containing invalid values and unknown keys.
6. Play with cheat mode: invincibility, level skip, ghost freeze, extra lives, speed boost.
7. Reach both game over and victory; enter names; verify the top-10 list persists.
8. Download and launch the packaged build from the platform.
9. Surprise recode task, 10 minutes.
10. Read the README aloud, confirming each required section exists.
11. Evaluator asks: "explain how the ghost AI decides its next tile" and "explain what happens when a config value is out of range." Both of you must answer both.

Log every failure. Fix them the same day.

**Day 30 — submit.**
- Final merge to `main`. Check filenames character by character.
- Confirm the repo contains: full source, packaging spec at root, `README.md`, `project-management/`, example config, `Makefile`, `.gitignore`.
- Confirm the platform build is live and reachable.
- Final push. Screenshot the repo state for your records.

---

## 3. Sprint summary

| Sprint | Days | Theme | A | B | Shared |
|---|---|---|---|---|---|
| 0 | 1–2 | Foundation | Makefile, gitignore, skeleton | Kanban, Gantt, README skeleton | Lib choice, constants, stubs, get A-Maze-ing |
| 1 | 3–4 | Config & CLI | config_loader, arg handling | Renderer bootstrap, Grid | First integration |
| 2 | 5–6 | Maze | maze.py adapter, placement | Maze rendering | Determinism check |
| 3 | 7–9 | Player & scores | highscore.py, sprites | player.py, scoring, HUD | Integration, corruption tests |
| 4 | 10–11 | Ghosts | Config keys, ghost visuals | ghost.py, all four behaviors | Difficulty tuning |
| 5 | 12–14 | Loop & screens | Level sequencing, menus, screens | State machine, timer, pause | Full playthrough |
| 6 | 15–16 | Cheat & freeze | README config + maze sections | cheat.py | Integration freeze, lint, tag |
| 7 | 17–19 | Robustness | UI & persistence edge cases | Gameplay edge cases | Hostile config suite, abuse hour |
| 8 | 20–21 | Packaging | Build spec, itch.io publish | Balance pass | Clean-machine install test |
| 9 | 22–24 | Documentation | README, architecture diagrams | Acceptance test plan | PM directory completion |
| 10 | 25–26 | The swap | Feature in B's code | Feature in A's code | Recode drills, clean reinstall |
| 11 | 27–28 | Compliance | Subject audit line by line | Gameplay & visual verification | Code freeze |
| 12 | 29–30 | Defense & submit | — | — | Mock evaluation, fixes, submit |

**Workload balance check:** A has 11 primary blocks, B has 11, and 13 shared blocks. If one of you runs ahead, take work from the next sprint of the *other* person's track rather than starting your own next task early — that keeps the integration points aligned.

---

## 4. Risk register

Put this in `project-management/risks.md` on Day 1 and update it weekly. "Risk analysis and possible mitigation" is a named requirement.

| Risk | Impact | Mitigation |
|---|---|---|
| A-Maze-ing package late, broken, or awkward API | Blocks Sprint 2 onward | Obtain Day 1. Isolate behind `maze.py`. Keep a hand-written test maze so gameplay work continues if the package is unavailable. |
| **One member unavailable** (illness, exam, other project) | With 2 people, half the capacity vanishes | The swap in Sprint 10, the shared blocks, and the stub contracts exist precisely for this. Also: never let a module go more than one sprint without the other person reading it. |
| Package reinstalled before review and your loader breaks | Fails a hard requirement at defense | Never modify their code. Rehearse a clean reinstall in Sprint 10. |
| mypy/flake8 debt accumulates | Panic cleanup in the final week | `make lint` before every commit; lint gate at every sprint merge; hard gate at Sprint 6. |
| Frozen build can't find assets or config | Packaging fails at review | Package on Day 20, not Day 29. Resolve paths relative to the executable. |
| Defense config breaks the loader | Non-functional verdict | The Sprint 7 hostile config suite is non-negotiable. |
| Ghost AI turns into a research project | Sprints 4–5 overrun | Ship one BFS chase first; differentiate personalities only once the loop works end to end. |
| PM documents written at the end | Obviously fabricated, loses points | Update `progress-log.md` at every sprint boundary, dated, honest about slippage. |
| Scope creep (sound, animations, extra modes) | Mandatory work unfinished | Nothing optional before Sprint 11, and only if the compliance audit is clean. |

---

## 5. Requirement coverage checklist

Verify each line before submitting. Sprint number in parentheses.

**Common instructions** — Python 3.10+ (S0) · flake8 (S0, S11) · mypy with exact flags (S0, S11) · type hints (all) · PEP 257 docstrings (all) · try/except throughout (S1, S7) · context managers (S1, S3) · Makefile six rules (S0) · `.gitignore` (S0) · pytest (S1+) · venv (S0)

**Detailed specifications** — exactly one CLI argument (S1) · JSON config with `#` comments (S1) · clamp + log + continue, unknown keys ignored, no traceback (S1, S7) · A-Maze-ing used as-is with `PERFECT=False` (S2) · loader adapts to their interface (S2) · generator failure handled (S2) · highscore persistent, robust to file errors, top 10, names max 10 alphanumeric+space, non-negative scores, loaded at start and saved at end, displayed in main menu (S3, S5)

**Game specifications** — maze per level, level 1 fixed seed and the rest random (S2, S5) · pacgums in most corridors (S2) · 4 super-pacgums in the corners (S2) · 4 ghosts one per corner (S2) · player starts at center (S2) · corridors-only movement, arrows and WASD (S3) · 3 lives, life lost on ghost contact, respawn at center, game over at zero (S3, S4) · level won when all pacgums eaten, game won at final level (S5) · X/Y/Z scoring, score never decreases (S3, S4) · ghosts autonomous, chase, flee when edible, respawn to corner after delay (S4) · cheat mode with all listed features (S6) · at least 10 levels, per-level time limit, score and lives carried between levels, pause/resume, name entry at end, return to main menu (S5)

**User interface** — main menu with Start / Highscores / Instructions / Exit (S5) · HUD with score, lives, level, remaining time (S3) · pause menu with resume and return to menu (S5) · game over screen with score and name prompt (S5) · victory screen with score, congratulations and name prompt (S5)

**Packaging** — free unlisted build on a public platform (S8) · fully functional (S8) · in-package instructions (S8) · full source and packaging spec at repo root (S8) · regenerable during review (S8, S10)

**Project management** — timeline/Gantt/Kanban (S0, S9) · progress vs. timeline (S9) · project analysis and choices (S9) · risk analysis and mitigation (S0, S9) · team organization (S9) · acceptance test plan (S9) · blocking points summary (S9)

**README** — exact italicized first line · Description · Instructions · Resources including AI usage · Configuration · Highscore with justification · Maze Generation · Implementation · General Software Architecture · Project Management · written in English (S9)

**Defense readiness** — recode drills (S10) · both members can explain every module (S10) · full mock evaluation (S12)
