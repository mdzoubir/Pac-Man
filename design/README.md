# Pac-Man 42 — Game Boy visual design

The visual spec for every screen and sprite of the game. It is the source of
truth: the code must follow it. Chosen by the team on 2026-10-17.

```
design/
├── README.md                 this spec
├── screens/NN-name.png       mockup of each screen, 800 × 600
├── screens/NN-name.html      same mockup, open in a browser
├── fonts/                    Silkscreen .ttf + license (OFL)
├── ui-sheet.png              preview of every UI image (section 9)
└── sprites/
    ├── sprites.json          every sprite frame as a 16 × 16 pixel grid
    ├── png/<name>.png        each frame at real size (16 × 16)
    ├── png/<name>@4x.png     each frame 4× bigger, for viewing
    └── sprite-sheet.png      all frames on one page, with names
```

## 1. Palette — only these 4 colours

| Name | Hex | RGB | Used for |
|---|---|---|---|
| DARKEST | `#0F380F` | (15, 56, 15) | walls, all text, Pac-Man, outlines, HUD bar, Blinky, selected menu bar |
| DARK | `#306230` | (48, 98, 48) | "42" closed cells, pacgums, Pinky, Clyde stripes. Never for small text |
| LIGHT | `#8BAC0F` | (139, 172, 15) | panels, dialog fill, empty name slots, Inky checker |
| LIGHTEST | `#9BBC0F` | (155, 188, 15) | background of every screen, eye whites, text on dark |

The only exception is the pause dimmer: DARKEST at 60 % opacity.

## 2. Type

Font: **Silkscreen** (Google Fonts, SIL Open Font License; ship the .ttf
with the game). Uppercase only.

| Use | Size | Weight |
|---|---|---|
| Game title | 80 | bold |
| Screen title (GAME OVER, YOU WIN!) | 64 | bold |
| Section title (HOW TO PLAY, HIGHSCORES, PAUSED) | 40 | bold |
| Menu items | 22 | regular |
| HUD, table rows, buttons | 18–20 | regular |
| Body | 14–16 | regular |
| Hints at the bottom | 13 | regular |

Numbers are padded with zeros: score 5 digits (`01230`), level 2 digits
(`03/10`), time `MM:SS`.

## 3. Layout and sizes

- Window **800 × 600**. Background LIGHTEST.
- HUD bar: top, full width, **52 px** high, DARKEST. Text LIGHTEST, 18 px,
  32 px side padding. Content: `SCORE 01230` · `LV 03/10` · `TIME 01:12` ·
  life icons on a LIGHTEST box (one Pac-Man per life, facing left).
- Maze area: below the HUD, 32 px left/right margin, centred.
  - `cell = min(736 // maze_width, 528 // maze_height)`
  - `wall = max(2, cell // 7)` (5 px when cell = 35)
  - Walls: DARKEST bars along the cell sides (same drawing rule as
    `src/ui/maze_view.py`). "42" cells (value 15): the whole cell filled DARK.
- Sprites are 16 × 16 pixels drawn at `scale = max(1, cell // 16)`, centred in
  their cell (32 px when cell = 35).
- Spacing step 8 px. Borders 4 px, big boxes 6 px.
- No round corners, no gradients, no blur. A "shadow" is a DARKEST
  rectangle offset 6 px right and 6 px down behind a box.
- "CHEAT ON" badge: bottom right, DARKEST box, LIGHTEST 12 px text, shown
  while any cheat is active.

## 4. UI pieces

| Piece | Look |
|---|---|
| Menu item, selected | full-width DARKEST bar, 48 px high, `▶` + label in LIGHTEST |
| Menu item, normal | no box, DARKEST label, indented to line up with the selected label |
| Primary button | 200 × 50, DARKEST fill, LIGHTEST text (`▶ SAVE`) |
| Secondary button | 200 × 50, 4 px DARKEST border, no fill |
| Dialog | 6 px DARKEST border, LIGHT fill, 6 px shadow |
| Panel | 4 px DARKEST border, LIGHT fill |
| Name slot | 38 × 46 LIGHT box, letter 24 px; the cursor slot is filled DARKEST and blinks every 0.5 s |
| Key cap | 30 px high, 3 px DARKEST border, key label inside |

## 5. Sprites

All in `sprites/sprites.json`. Each sprite is 16 strings of 16 characters:
`.` transparent, `0` DARKEST, `1` DARK, `2` LIGHT, `3` LIGHTEST. Row 0 is
the top. Draw each non-`.` pixel as a `scale × scale` square.

| Sprite names | What | Animation |
|---|---|---|
| `pacman_{right,left,up,down}_{0,1,2}` | Pac-Man, mouth closed / half / open | loop 0→1→2→1, 0.06 s per frame while moving; stopped = frame 1; faces last direction moved |
| `pacman_death_{0..5}` | death | 0.15 s per frame, game frozen, ghosts hidden, then the Ready screen |
| `ghost_{blinky,pinky,inky,clyde}_{dir}_{a,b}` | the 4 ghosts, eyes looking where they go | skirt a/b swaps every 0.15 s |
| `ghost_frightened_{a,b}` | edible ghost (all 4 the same) | after a super pacgum |
| `ghost_frightened_end_{a,b}` | inverted edible ghost | last 2 s of the edible time: swap with `ghost_frightened` every 0.2 s |
| `ghost_eyes_{dir}` | eaten ghost, eyes only | goes back to its corner, normal again after the respawn delay |
| `pacgum` | small dot | — |
| `super_pacgum_{0,1}` | big dot / ring | swap every 0.25 s |

The 4 ghosts are told apart by **texture**, because there are only 4 shades:

| Ghost | Texture | Start corner |
|---|---|---|
| Blinky | solid DARKEST | top-left |
| Pinky | DARK fill, DARKEST outline | top-right |
| Inky | DARKEST / LIGHT checker, outline | bottom-left |
| Clyde | DARK / LIGHT vertical stripes, outline | bottom-right |

Points label: when a ghost is eaten, `200` (bold 16 px, DARKEST) appears
where it was for 0.8 s.

## 6. Screens

| # | Screen | Content | Keys |
|---|---|---|---|
| 01 | Main menu | title box `PAC-MAN` / `42 EDITION` with shadow; boxed menu START GAME, HIGHSCORES, INSTRUCTIONS, EXIT; decorative row of dots + Pac-Man + 4 ghosts; hints and `BEST 00000` at the bottom | ↑ ↓, Enter |
| 02 | Instructions | CONTROLS (arrows / WASD, P / ESC pause, Enter), POINTS (pacgum +10, super +50, ghost +200, values from config), CHEAT MODE (F1 invincible, F2 skip level, F3 freeze ghosts, F4 +1 life, F5 speed boost, F6 eat all dots), 3 rules box | Esc back |
| 03 | Highscores | table of 10 rows: RANK, NAME, SCORE, LV; rows alternate LIGHT / LIGHTEST; the newest entry is highlighted DARKEST | Esc back |
| 04 | Ready | game screen with everything at its start place + dialog `LEVEL 03` / `READY!` above the centre, shown 2 s | — |
| 05 | Playing | HUD + maze + sprites + CHEAT ON badge when active | arrows / WASD, P / Esc |
| 06 | Pause | game frozen, maze dimmed (DARKEST 60 %, HUD not dimmed); dialog `PAUSED` with RESUME / MAIN MENU | ↑ ↓, Enter, P / Esc resume |
| 07 | Level cleared | empty maze + dialog `LEVEL 03` / `CLEAR!`, time left, score, lives, `NEXT: LEVEL 04` | Enter |
| 08 | Game over | death sprite + `GAME OVER` + Blinky; score panel (score, level, `NEW BEST! #n` badge if it enters the top 10); name entry (10 slots, A-Z 0-9 space); SAVE / SKIP | letters, Backspace, Enter, Esc |
| 09 | Victory | `YOU WIN!` box, Pac-Man + 4 edible ghosts, final score + lives left, name entry, SAVE / SKIP | same as 08 |

All numbers and names on the mockups are placeholders.

## 7. Screen flow

```
MENU ── Start ──▶ READY (2 s) ──▶ PLAYING ◀──▶ PAUSE (P / Esc)
                    ▲               │
                    │               ├─ all dots eaten ─▶ LEVEL CLEAR ─▶ READY (next level)
                    └─ caught ──────┤   (one life less, same level)
                                    ├─ time up ─▶ lose a life (to confirm)
                                    ├─ lives = 0 ─▶ GAME OVER ─▶ name ─▶ HIGHSCORES
                                    └─ level 10 cleared ─▶ VICTORY ─▶ name ─▶ HIGHSCORES
HIGHSCORES / INSTRUCTIONS ── Esc ──▶ MENU
MENU ── Exit ──▶ save highscores, close
PAUSE ── Main menu ──▶ MENU
```

## 8. Still to decide together

1. Cheat keys F1–F6 as listed above.
2. What happens when the timer reaches 0 (proposed: lose a life).
3. Moving the HUD from the bottom (current `maze_view.py`) to the top.

## 9. UI images (font, keys, buttons, badges, icons)

Everything is under `sprites/png/ui/`, so the renderer loads it with
`draw_ui_image("ui/...", x, y, width, height)`. Preview of all of it:
`design/ui-sheet.png`. Font files and license: `design/fonts/`.

| Folder | What | Size |
|---|---|---|
| `ui/font/{regular,bold}/{dark,light}/<char>.png` | one image per character: `A`–`Z`, `0`–`9`, symbols (`colon`, `exclamation`, `question`, `period`, `comma`, `dash`, `slash`, `hash`, `apostrophe`, `quote`, `lparen`, `rparen`, `plus`, `percent`, `ampersand`, `asterisk`, `equals`, `less`, `greater`, `underscore`, `space`) and extra glyphs (`arrow_up`, `arrow_down`, `arrow_left`, `arrow_right`, `cursor` ▶, `dot` ·). `dark` = DARKEST, for light backgrounds; `light` = LIGHTEST, for dark backgrounds | 7 px high, width per char in `font.json` |
| `ui/font/font.json` | char → file name, `width` (regular) and `bold_width` | — |
| `ui/keys/<key>.png`, `<key>-pressed.png` | key caps: `up down left right w a s d p esc enter space backspace f1`–`f6` | 30 px high |
| `ui/buttons/<word>-normal.png`, `-selected.png` | `save skip ok back retry quit` | 200 × 50 |
| `ui/badges/<name>.png` | `cheat-on new-best paused ready` | 26 px high |
| `ui/slots/empty.png`, `cursor.png` | name entry slot | 38 × 46 |
| `ui/titles/<name>.png`, `<name>-light.png` | ready-made bold titles: `game-over you-win` (40 px capitals), `how-to-play highscores paused ready clear` (25 px), `controls points cheat-mode` (15 px) | — |
| `ui/icons/<name>.png`, `@4x` | `heart clock trophy star lock` | 16 × 16 |

### Drawing text with the font

The letters are pixel art at their real size: a capital letter is 5 px
high, starting 1 px below the top of the 7 px image. Draw them bigger
with a whole number `k` so they stay sharp (`k = 2` → 10 px capitals,
like the menu text; `k = 3` → name slots; `k = 4` → 20 px):

```
x_now = x
for each char in the text:
    w = font.json width of char
    draw_ui_image("ui/font/regular/dark/<file>", x_now, y, w * k, 7 * k)
    x_now += w * k
```

Each image already has 1 px of space on both sides, so the letters
need no extra gap. Text width = sum of the widths × `k`, which also
gives the x to centre it: `(screen_width - text_width) // 2`.
