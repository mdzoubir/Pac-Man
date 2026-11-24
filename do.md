### Complete Renderer & Pygame Technical Reference

To comply with the project's graphical library constraint (every graphical operation must have a direct equivalent in **MiniLibX**), `pygame` is strictly isolated inside `src/renderer.py`. High-level `pygame` helpers (`pygame.draw`, `pygame.transform`, `pygame.font`, `pygame.time.Clock`) are intentionally avoided in favor of low-level pixel-buffer operations.

---

### Part 1: Pygame Primitives & MiniLibX Equivalents

#### 1. `pygame.init()`
* **What it is:** The global initialization routine for the Pygame library.
* **How it works:** Internally iterates through all imported Pygame subsystems (display, event queue, timers, etc.) and initializes their underlying C/SDL backends so hardware and OS windowing resources can be requested. If a module fails to initialize (such as audio in a headless environment), it catches the failure silently without raising an exception.
* **Parameters:** None.
* **Return value:** A tuple of two integers `(numpass, numfail)` indicating how many modules initialized successfully and how many failed.
* **MiniLibX equivalent:** `mlx_init()` (initializes the connection to the display server and returns the `mlx` context pointer).

---

#### 2. `pygame.display.set_mode(size=(0, 0), flags=0, depth=0, display=0, vsync=0)`
* **What it is:** The window creation and display surface allocation function.
* **How it works:** Requests a graphical window from the operating system's window manager with the given pixel dimensions and allocates the primary drawable frame buffer associated with that window.
* **Parameters:**
  * `size` (`Tuple[int, int]`): Window width and height in pixels (`(width, height)`).
  * `flags` (`int`, optional): Display mode bitmask (e.g., `0` for a standard windowed buffer; `pygame.FULLSCREEN`, `pygame.RESIZABLE`, etc.).
  * `depth` (`int`, optional): Color bit depth (`0` auto-selects the system default, typically 32-bit).
  * `display` (`int`, optional): Monitor index on multi-screen setups (`0` is primary).
  * `vsync` (`int`, optional): Enables vertical synchronization when set to `1`.
* **Return value:** A `pygame.Surface` object (`self.screen`) representing the visible window's pixel buffer.
* **MiniLibX equivalent:** `mlx_new_window(mlx, width, height, title)` paired with a full-screen frame buffer via `mlx_new_image(mlx, width, height)`.

---

#### 3. `pygame.display.set_caption(title, icontitle=None)`
* **What it is:** The window title configuration function.
* **How it works:** Sends a metadata request to the OS window manager to update the text displayed in the window's title bar and task switcher.
* **Parameters:**
  * `title` (`str`): The main title string displayed in the window bar (`"Pac-Man"`).
  * `icontitle` (`Optional[str]`, optional): Optional shorter title used when the window is minimized/iconified on certain window managers.
* **Return value:** `None`.
* **MiniLibX equivalent:** Passed directly as the fourth argument (`title`) when calling `mlx_new_window(mlx, width, height, "Pac-Man")`.

---

#### 4. `pygame.display.flip()`
* **What it is:** The full-screen buffer presentation function.
* **How it works:** Swaps the back buffer (where all `fill` and `blit` calls accumulated during the current frame) with the front display buffer, making the entire rendered frame visible simultaneously and preventing visual tearing.
* **Parameters:** None.
* **Return value:** `None`.
* **MiniLibX equivalent:** Pushing the completed frame image to the window via `mlx_put_image_to_window(mlx, win, frame_img, 0, 0)` and flushing the display queue with `mlx_do_sync(mlx)`.

---

#### 5. `pygame.quit()`
* **What it is:** The clean shutdown routine for all Pygame subsystems.
* **How it works:** Uninitializes all active Pygame modules, closes the OS graphical window, and frees allocated display resources without terminating the Python interpreter process—allowing post-game operations (such as saving highscores) to run before exit.
* **Parameters:** None.
* **Return value:** `None`.
* **MiniLibX equivalent:** `mlx_destroy_window(mlx, win)` followed by `mlx_destroy_display(mlx)`.

---

#### 6. `pygame.event.get(eventtype=None, pump=True, exclude=None)`
* **What it is:** The OS event queue polling function.
* **How it works:** Pumps the OS event loop, fetches pending input and window events from the internal event queue, and removes them so each event is processed once per frame.
* **Parameters:**
  * `eventtype` (`Optional[int | Sequence[int]]`, optional): Filters returned events to specific types (`None` returns all events).
  * `pump` (`bool`, optional): Calls `pygame.event.pump()` internally to keep the window responsive to the OS (`True` by default).
  * `exclude` (`Optional[int | Sequence[int]]`, optional): Event types to omit from retrieval.
* **Return value:** A `list` of `pygame.event.Event` objects, each containing `.type` and event-specific attributes (such as `.key`).
* **MiniLibX equivalent:** Internal event polling handled automatically by `mlx_loop(mlx)` dispatching to registered hooks.

---

#### 7. `pygame.QUIT`, `pygame.KEYDOWN`, and `pygame.K_*` Constants
* **What they are:** Integer event-type and keycode constants used to classify polled events.
* **How they work:** `pygame.QUIT` matches the OS window close signal. `pygame.KEYDOWN` matches a key press event, where `event.key` holds an integer keycode mapped in `KEY_NAMES` against constants (`pygame.K_UP`, `pygame.K_DOWN`, `pygame.K_LEFT`, `pygame.K_RIGHT`, `pygame.K_RETURN`, `pygame.K_ESCAPE`, `pygame.K_BACKSPACE`, `pygame.K_SPACE`, `pygame.K_a`–`pygame.K_z`, `pygame.K_0`–`pygame.K_9`, `pygame.K_F1`–`pygame.K_F6`).
* **Parameters / Return value:** Integer constants used for equality and dictionary lookups.
* **MiniLibX equivalent:** `mlx_hook(win, 17, 0, close_handler, param)` (`DestroyNotify`) and `mlx_key_hook(win, key_handler, param)` receiving X11/macOS integer keycodes.

---

#### 8. `pygame.Surface(size, flags=0, depth=0, masks=None)` & `pygame.SRCALPHA`
* **What it is:** Off-screen pixel buffer constructor.
* **How it works:** Allocates a raw 2D pixel array in system RAM. Passing `pygame.SRCALPHA` allocates 4 channels `(R, G, B, A)` per pixel instead of 3 `(R, G, B)`, enabling per-pixel alpha transparency for sprites and font glyphs.
* **Parameters:**
  * `size` (`Tuple[int, int]`): Buffer dimensions `(width, height)` in pixels.
  * `flags` (`int`, optional): Surface flags (`pygame.SRCALPHA` enables per-pixel alpha transparency).
  * `depth` (`int`, optional): Color bit depth (`0` infers 32-bit when `SRCALPHA` is set).
  * `masks` (`Optional[Tuple[int, int, int, int]]`, optional): Custom RGBA bitmasks (`None` uses standard channel layout).
* **Return value:** A new off-screen `pygame.Surface` object.
* **MiniLibX equivalent:** `mlx_new_image(mlx, width, height)` (allocates a 32-bit RGBA/BGRA pixel buffer in memory).

---

#### 9. `surface.fill(color, rect=None, special_flags=0)`
* **What it is:** Solid-color pixel buffer fill method.
* **How it works:** Iterates across the target `Surface` memory buffer (`self.screen` or a cached rectangle buffer) and overwrites every pixel with the given RGB color.
* **Parameters:**
  * `color` (`Color`): A 3-element `(red, green, blue)` or 4-element `(red, green, blue, alpha)` tuple with values from `0` to `255`.
  * `rect` (`Optional[pygame.Rect]`, optional): Sub-rectangle to fill (`None` fills the entire surface).
  * `special_flags` (`int`, optional): Blend mode flags (`0` performs direct replacement).
* **Return value:** A `pygame.Rect` representing the modified region of the surface.
* **MiniLibX equivalent:** Retrieving the raw buffer pointer via `mlx_get_data_addr()` and writing the packed color integer across all `width * height` pixels.

---

#### 10. `screen.blit(source, dest, area=None, special_flags=0)`
* **What it is:** Pixel-block copy ("bit-block transfer") method.
* **How it works:** Copies pixels from an off-screen `source` `Surface` onto `self.screen` at top-left coordinates `dest`, alpha-blending transparent pixels when `SRCALPHA` is enabled on `source`.
* **Parameters:**
  * `source` (`pygame.Surface`): The off-screen buffer to copy from.
  * `dest` (`Tuple[int, int]`): Top-left `(x, y)` pixel coordinates on the destination surface.
  * `area` (`Optional[pygame.Rect]`, optional): Optional sub-region of `source` to copy (`None` copies the entire source surface).
  * `special_flags` (`int`, optional): Optional blend mode flags (`0` uses standard copy/alpha-blend).
* **Return value:** A `pygame.Rect` describing the affected area on the destination surface.
* **MiniLibX equivalent:** `mlx_put_image_to_window(mlx, win, img, x, y)` (or copying sprite pixels into the main frame buffer at offset `(x, y)`).

---

#### 11. `pygame.image.load(fileobj, namehint="")`
* **What it is:** Disk image file loader and decoder.
* **How it works:** Reads an image file (`.png` sprites and bitmap font glyphs) from disk, decodes its compressed pixel data and alpha channel, and stores the result in a new off-screen `Surface`. Raises an exception if the file is missing or unreadable.
* **Parameters:**
  * `fileobj` (`str | IO`): File path string or file-like stream pointing to the image.
  * `namehint` (`str`, optional): Optional filename extension hint when loading from a raw stream.
* **Return value:** A `pygame.Surface` containing the decoded image at its native resolution.
* **MiniLibX equivalent:** `mlx_png_file_to_image(mlx, path, &width, &height)` or `mlx_xpm_file_to_image(mlx, path, &width, &height)`.

---

#### 12. `surface.get_size()`
* **What it is:** Image dimension query method.
* **How it works:** Reads the width and height fields directly from the `Surface` header without scanning the pixel buffer.
* **Parameters:** None.
* **Return value:** A 2-element tuple `(width, height)` of integers in pixels.
* **MiniLibX equivalent:** The `&width` and `&height` integer out-parameters populated by `mlx_png_file_to_image()` / `mlx_xpm_file_to_image()`.

---

#### 13. `surface.get_at((x, y))` & `surface.set_at((x, y), color)`
* **What they are:** Single-pixel read and write methods.
* **How they work:** `get_at((x, y))` reads the color value at `(x, y)` from the source image buffer, and `set_at((x, y), color)` writes that color value into `(x, y)` of the destination buffer. Together, they implement manual nearest-neighbor scaling (`x * src_w // width`, `y * src_h // height`) in pure Python instead of calling `pygame.transform.scale()`.
* **Parameters:**
  * `get_at`: `pos` (`Tuple[int, int]`) — `(x, y)` pixel coordinates.
  * `set_at`: `pos` (`Tuple[int, int]`) — `(x, y)` pixel coordinates; `color` (`Color`) — pixel `(R, G, B, A)` value to write.
* **Return value:** `get_at` returns a `pygame.Color` `(R, G, B, A)` object; `set_at` returns `None`.
* **MiniLibX equivalent:** Computing the byte offset `y * line_length + x * (bits_per_pixel // 8)` inside the pointer returned by `mlx_get_data_addr()` to read and write pixels directly.

---

### Part 2: `Renderer` Class Methods (`src/renderer.py`)

#### 1. `Renderer.__init__(self, width: int = 1600, height: int = 1200) -> None`
* **What it does:** Initializes Pygame, opens the `1600 × 1200` window titled `"Pac-Man"`, records the initial high-resolution timestamp (`time.perf_counter()`), and initializes three in-memory caches (`self.rectangles`, `self.images`, and `self._glyph_sizes`).
* **Parameters:**
  * `width` (`int`, default `1600`): Window width in pixels.
  * `height` (`int`, default `1200`): Window height in pixels.
* **Return value:** `None`.

---

#### 2. `Renderer.get_keys(self) -> List[str]`
* **What it does:** Polls all pending Pygame events for the current frame, translating window close events into `"quit"` and recognized key presses into normalized string names via `KEY_NAMES` while ignoring unrecognized keys.
* **Parameters:** None (`self`).
* **Return value:** `List[str]` of pressed key names (e.g., `["up", "space"]`, or `["quit"]`).

---

#### 3. `Renderer.close(self) -> None`
* **What it does:** Calls `pygame.quit()` to close the graphical window and release Pygame resources cleanly without exiting the process, allowing the caller to persist highscores to disk afterward.
* **Parameters:** None (`self`).
* **Return value:** `None`.

---

#### 4. `Renderer.show_frame(self, fps: int = 60) -> float`
* **What it does:** Presents the completed frame via `pygame.display.flip()`, calculates elapsed frame time using `time.perf_counter()`, sleeps (`time.sleep`) for any remaining time to cap frame rate at `fps` (mapping to C's `clock_gettime` + `usleep`), and computes delta time (`dt`).
* **Parameters:**
  * `fps` (`int`, default `60`): Target maximum frames per second.
* **Return value:** `float` — elapsed seconds since the previous frame, clamped to at most `0.05` seconds to prevent physics/movement jumps after lag spikes.

---

#### 5. `Renderer.clear_screen(self, color: Color = BACKGROUND_COLOR) -> None`
* **What it does:** Fills the entire window buffer (`self.screen`) with a single solid RGB color at the start of a frame.
* **Parameters:**
  * `color` (`Color`, default `BACKGROUND_COLOR`): RGB color tuple `(red, green, blue)`.
* **Return value:** `None`.

---

#### 6. `Renderer.draw_rectangle(self, x: int, y: int, width: int, height: int, color: Color = WALL_COLOR) -> None`
* **What it does:** Draws a filled rectangle at `(x, y)`. On the first call for a given `(width, height, color)` combination, it creates and caches an off-screen `Surface` in `self.rectangles`; subsequent calls reuse and `blit` that cached buffer directly.
* **Parameters:**
  * `x` (`int`): Left edge X-coordinate in pixels.
  * `y` (`int`): Top edge Y-coordinate in pixels.
  * `width` (`int`): Rectangle width in pixels.
  * `height` (`int`): Rectangle height in pixels.
  * `color` (`Color`, default `WALL_COLOR`): Fill color as `(red, green, blue)`.
* **Return value:** `None`.

---

#### 7. `Renderer.load_image(self, filename: str, width: int, height: int) -> pygame.Surface`
* **What it does:** Loads a sprite from `SPRITES_DIR / filename`, resizes it to `width × height` using manual nearest-neighbor pixel copying (`get_at` / `set_at`), and caches the result in `self.images` keyed by `(filename, width, height)`. Prints an error to `stderr` and calls `sys.exit(1)` if the file cannot be loaded.
* **Parameters:**
  * `filename` (`str`): Sprite file name relative to `SPRITES_DIR` (e.g., `"pacman_0.png"`).
  * `width` (`int`): Target width in pixels.
  * `height` (`int`): Target height in pixels.
* **Return value:** `pygame.Surface` containing the resized sprite with alpha transparency (`SRCALPHA`).

---

#### 8. `Renderer.draw_image(self, name: str, center_x: int, center_y: int, size: int) -> None`
* **What it does:** Loads/retrieves a square sprite of `size × size` pixels via `load_image` and blits it onto `self.screen` centered on `(center_x, center_y)` by offsetting top-left coordinates by `size // 2`.
* **Parameters:**
  * `name` (`str`): Sprite file name under `SPRITES_DIR`.
  * `center_x` (`int`): Center X-coordinate in pixels.
  * `center_y` (`int`): Center Y-coordinate in pixels.
  * `size` (`int`): Width and height of the square sprite in pixels.
* **Return value:** `None`.

---

#### 9. `Renderer.draw_ui_image(self, name: str, x: int, y: int, width: int, height: int) -> None`
* **What it does:** Loads/retrieves an image scaled to `width × height` via `load_image` and blits it onto `self.screen` with its top-left corner at `(x, y)`.
* **Parameters:**
  * `name` (`str`): Image file name under `SPRITES_DIR`.
  * `x` (`int`): Left edge X-coordinate in pixels.
  * `y` (`int`): Top edge Y-coordinate in pixels.
  * `width` (`int`): Target width in pixels.
  * `height` (`int`): Target height in pixels.
* **Return value:** `None`.

---

#### 10. `Renderer.draw_sprite_text(self, text: str, x: int, y: int, scale: int = 1, shade: str = "dark") -> None`
* **What it does:** Renders text left-to-right without any font engine (`pygame.font`). Converts `text` to uppercase, maps each letter, digit, or supported symbol (`:`, `/`, `!`, `-`) to its corresponding PNG glyph under `ui/font/regular/{shade}/`, scales and blits each glyph via `draw_ui_image`, and advances `cursor_x` (adding `4 * scale` pixels for spaces and `(width - 1) * scale` after each glyph). Unsupported characters and invalid scales/shades are safely skipped.
* **Parameters:**
  * `text` (`str`): String to render.
  * `x` (`int`): Starting left X-coordinate in pixels.
  * `y` (`int`): Top Y-coordinate in pixels.
  * `scale` (`int`, default `1`): Integer enlargement multiplier for glyph dimensions.
  * `shade` (`str`, default `"dark"`): Glyph color theme (`"dark"` or `"light"`).
* **Return value:** `None`.

---

#### 11. `Renderer._glyph_size(self, filename: str) -> Optional[Tuple[int, int]]`
* **What it does:** Internal helper that queries and caches the native `(width, height)` pixel dimensions of a bitmap font glyph image in `self._glyph_sizes` so glyph headers are read from disk only once.
* **Parameters:**
  * `filename` (`str`): Glyph file path relative to `SPRITES_DIR`.
* **Return value:** `Optional[Tuple[int, int]]` — the native `(width, height)` in pixels, or `None` if the glyph file does not exist or fails to load.