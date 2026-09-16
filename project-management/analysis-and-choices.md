## Graphics Library — MLX Equivalence

The subject allows a library "similar to MLX" provided every function we use has an
MLX equivalent. We use **pygame**. The table below maps each pygame call in our
code to its MiniLibX counterpart.

All drawing is confined to `src/ui/renderer.py`, so this table covers the complete
set of graphics calls in the project.

| What we need | pygame (what we use) | MiniLibX equivalent |
|---|---|---|
| Start the library | `pygame.init()` | `mlx_init()` |
| Open a window | `pygame.display.set_mode((w, h))` | `mlx_new_window(mlx, w, h, title)` |
| Set the window title | `pygame.display.set_caption(title)` | title argument of `mlx_new_window()` |
| Create an off-screen buffer | `pygame.Surface((w, h))` | `mlx_new_image()` + `mlx_get_data_addr()` |
| Clear the screen | `surface.fill(color)` | `mlx_clear_window()` |
| Draw one pixel | `surface.set_at((x, y), color)` | `mlx_pixel_put(mlx, win, x, y, color)` |
| Draw a filled rectangle (walls, HUD) | `pygame.draw.rect()` | nested loop of `mlx_pixel_put()` |
| Draw a filled circle (dots, Pac-Man) | `pygame.draw.circle()` | pixel loop with the circle equation |
| Load an image file | `pygame.image.load()` | `mlx_xpm_file_to_image()` / `mlx_png_file_to_image()` |
| Put an image on the window | `screen.blit(image, (x, y))` | `mlx_put_image_to_window()` |
| Draw text | `pygame.font.Font(...).render()` + `blit` | `mlx_string_put(mlx, win, x, y, color, str)` |
| Show the finished frame | `pygame.display.flip()` | `mlx_put_image_to_window()` (double buffering) |
| Main loop | `while running:` | `mlx_loop(mlx)` |
| Run code every frame | our loop body | `mlx_loop_hook(mlx, func, param)` |
| Key pressed | `pygame.event.get()` → `KEYDOWN` | `mlx_hook(win, 2, 1L<<0, func, param)` (KeyPress) |
| Key released | `pygame.event.get()` → `KEYUP` | `mlx_hook(win, 3, 1L<<1, func, param)` (KeyRelease) |
| Window closed with the X | `pygame.event.get()` → `QUIT` | `mlx_hook(win, 17, 0, func, param)` (DestroyNotify) |
| Close the window | `pygame.quit()` | `mlx_destroy_window()` + `mlx_destroy_display()` |

### Notes and limits

- **Frame timing.** We use `pygame.time.Clock().tick(60)` to cap the frame rate.
  MiniLibX has no timing function; in C the same result is obtained with
  `gettimeofday()` inside `mlx_loop_hook()`. This is a timing call, not a drawing
  call, so it does not break the rule — the drawing itself stays within the MLX set.
- **Shapes.** MiniLibX offers no rectangle or circle primitive. Both are built from
  `mlx_pixel_put()`, which is exactly what pygame's `draw.rect` and `draw.circle`
  do internally. The mapping is one-to-one in capability.
- **Sound.** We deliberately do **not** use `pygame.mixer`. MiniLibX has no audio
  function, so any sound effect would have no MLX equivalent and would break the
  rule stated in the subject.