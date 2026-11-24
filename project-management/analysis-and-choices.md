## Graphics Library — MLX Equivalence

The subject allows a library "similar to MLX" provided every function we use has an
MLX equivalent. We use **pygame-ce** (the maintained version of pygame, with the
same `import pygame` and the same functions). We chose it over plain pygame
because plain pygame has no ready-made build for Python 3.14. The table below
maps each pygame call in our code to its MiniLibX counterpart.

All drawing is confined to `src/ui/renderer.py`, so this table covers the complete
set of graphics calls in the project.

| What we need | pygame (what we use) | MiniLibX equivalent |
|---|---|---|
| Start the library | `pygame.init()` | `mlx_init()` |
| Open a window | `pygame.display.set_mode((w, h))` | `mlx_new_window(mlx, w, h, title)` |
| Set the window title | `pygame.display.set_caption(title)` | title argument of `mlx_new_window()` |
| Create an off-screen image | `pygame.Surface((w, h))` | `mlx_new_image()` + `mlx_get_data_addr()` |
| Fill an image with one colour | `surface.fill(color)` | write the colour in every pixel of the image buffer |
| Transparent pixels in an image | `pygame.Surface(..., pygame.SRCALPHA)` | transparency value in the image buffer |
| Clear the screen | `screen.fill(color)` | `mlx_clear_window()` |
| Draw one pixel | `surface.set_at((x, y), color)` | `mlx_pixel_put()` / writing one pixel in an image buffer |
| Put an image on the window | `screen.blit(image, (x, y))` | `mlx_put_image_to_window()` |
| Draw text | `pygame.font.Font(...).render()` + `blit` | `mlx_string_put(mlx, win, x, y, color, str)` |
| Show the finished frame | `pygame.display.flip()` | `mlx_put_image_to_window()` (double buffering) |
| Main loop | `while running:` | `mlx_loop(mlx)` |
| Run code every frame | our loop body | `mlx_loop_hook(mlx, func, param)` |
| Key pressed | `pygame.event.get()` → `KEYDOWN` | `mlx_hook(win, 2, 1L<<0, func, param)` (KeyPress) |
| Window closed with the X | `pygame.event.get()` → `QUIT` | `mlx_hook(win, 17, 0, func, param)` (DestroyNotify) |
| Close the window | `pygame.quit()` | `mlx_destroy_window()` + `mlx_destroy_display()` |

### Notes and limits

- **Frame timing.** We measure the time between frames with `time.perf_counter()`
  and cap the frame rate with `time.sleep()`, instead of `pygame.time.Clock`.
  Both are standard library, not pygame, and map directly to C
  (`clock_gettime()` and `usleep()`/`nanosleep()`) inside `mlx_loop_hook()`.
  This is timing, not drawing, so the drawing itself stays within the MLX set.
- **Shapes.** MiniLibX offers no rectangle or circle primitive, so we do **not** use
  `pygame.draw`. A shape is built the MLX way: an image is created
  (`pygame.Surface` = `mlx_new_image`), filled with `fill` or pixel by pixel with
  `set_at` using the circle equation (`mlx_pixel_put` into the image buffer), and
  put on the window with `blit` (`mlx_put_image_to_window`).
- **Speed.** Drawing every circle pixel by pixel on every frame is too slow with
  hundreds of pacgums. Each shape image is therefore built **once** per size and
  colour, stored in a dictionary, and only blitted afterwards. This is the usual
  MLX technique: prepare images once, put them on the window many times.
- **Sound.** We deliberately do **not** use `pygame.mixer`. MiniLibX has no audio
  function, so any sound effect would have no MLX equivalent and would break the
  rule stated in the subject.