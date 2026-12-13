# Project analysis and implementation choices

Reviewed against source on 2026-12-12.

| Decision | Reason | Tradeoff / evidence |
|---|---|---|
| Split around/inside the maze | Let both teammates work through stable interfaces | arochd owns app flow; mzoubir owns gameplay/rendering; shared changes require integration checks |
| Config before opening a window | Invalid/unreadable input fails cleanly before allocating graphics | `pac-man.py`, `Config.load()`; defaults for bad types, clamp numeric bounds |
| Width 14..50, height 10..50 | Generator's 7x5 pattern needs twice its dimensions | External `_add_42_to_maze()` checks width>=14, height>=10; minimum-maze regression checks closed pattern cells |
| External generator adapter | Keep assigned package unchanged and isolate its API | `generate_maze()` passes `perfect=False`, validates sizes/output and returns Grid |
| First seed fixed, later seeds random | Reproduce opening maze while varying later levels | `Game.create_level()` passes config seed only for level one |
| At least ten configured levels | Follow the minimum requirement without discarding extra levels | Config pads short lists; HUD/end screens receive actual list length |
| State-machine Game | Separate input, update and drawing; avoid input-dependent rendering | Menu/playing/paused/level done/end/highscores states; paused state skips update |
| Menu and Screens objects | Share existing renderer and encapsulate screen drawing | Menu owns its cursor; Screens shares one scaling method; Game owns lifecycle/end-screen input |
| Bitmap text in two green shades | Match pixel artwork without an OS font engine | Regular glyph sets only; no JSON font metadata required |
| Static instructions with dynamic point overlay | Preserve artwork while reflecting validated config values | Menu draws artwork, covers old values and draws current config points |
| Greedy ghost targeting | Simple varied chase targets and low per-frame work | Uses distance-based neighbour choices, not the BFS proposed in the original plan |
| One cheat toggle plus skip key | Small understandable feature set | C enables invincibility and frozen time; K only skips while enabled |
| Top-ten JSON highscores | Simple portable persistence with validation | Missing/corrupt input handled; in-memory rollback implemented on save failure; atomic replacement deferred |
| One-file PyInstaller build, zipped | Reviewers can download and run one file without installing Python | pacman.spec bundles sprites and the default config; make package builds pacman-linux.zip (binary, config.json, INSTRUCTIONS.txt); Linux only, built and tested on Linux; uploaded to itch.io as a restricted build |

## Graphics boundary and MLX equivalence

Only `src/ui/renderer.py` imports pygame. The dependency is `pygame-ce`, which
provides the same import name. The current primitives map to MLX-style operations:

| Renderer operation | pygame operation | MLX-style counterpart |
|---|---|---|
| Initialize/open | init, display.set_mode/set_caption | mlx_init, mlx_new_window |
| Create/fill image | Surface, set_at | mlx_new_image and pixel buffer writes (solid colours are built pixel by pixel, since MLX has no fill) |
| Load PNG pixels | image.load | mlx_png_file_to_image, or mlx_xpm_file_to_image after converting sprites to XPM, depending on the MLX build |
| Read/copy image pixels | get_size, get_at, set_at | image dimensions and buffer reads/writes |
| Put image | blit onto the screen | mlx_put_image_to_window |
| Present | display.flip | no flip in MLX: frames are drawn with mlx_put_image_to_window from a loop hook |
| Read events/close | event.get, KEYDOWN/QUIT, quit | mlx_hook / mlx_key_hook, mlx_loop, mlx_destroy_window |

Scaling copies pixels manually in the renderer. Text uses image glyphs rather
than pygame.font. Timing uses standard-library perf_counter/sleep. No pygame.draw,
transform or mixer is required. Equivalence remains subject to peer evaluation;
this mapping documents the approach rather than guaranteeing an assessment result.

## Asset cleanup rule

Keep every image reached by literal paths, every directional Pac-Man/ghost sprite,
every eaten/frightened state, and every supported alphanumeric/symbol glyph in
both shades. Remove unused animation exports, bold fonts, unsupported symbols,
unused panels/buttons and font metadata. Keep the generator wheel,
source and management evidence even when they are not loaded by
the runtime. Dependency environments and personal saved scores remain local.

Cleanup outcome: unused design assets removed; 121 runtime PNGs retained (27 gameplay,
14 UI artwork, 80 regular font glyphs).
