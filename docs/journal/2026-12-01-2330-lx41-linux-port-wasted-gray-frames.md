# 2026-12-01: Linux port: gray frames on the WASTED screen, every frame captured (lx41, #4741)

Reported from playing the port (RX 5700 XT, RADV, 2560x1440 desktop, `Renderer=gles2`, maybe Vulkan too): the WASTED
screen is right most of the time, but on some frames the world is gray. lx35 had captured a few frozen frames of each
death and found nothing (#4741's comments); an intermittent per-frame fault needs every frame.

**Capture.** lx35's scene hook and kill switch (scratch only, never in `src/`), plus a scratch-only per-frame dump:
from the death on, every frame for 300 to 2500 frames, which covers the dead-baby camera, the WASTED text, the fade to
black and the respawn's fade in. Three ways, since a read-back changes the timing a race needs:

- synchronous: the back buffer read at each swap (`GTASA_PORT_SCREENSHOT`'s path), 1/4 size;
- asynchronous GL: the back buffer scaled into a 640x360 or 320x180 framebuffer and read into a ring of four pixel
  buffers, mapped three frames later (no stall);
- asynchronous Vulkan, **through a real swapchain**: the swapchain image copied into a host buffer after the swap's
  pass in the same submission, written once that frame's fence has signalled. Offscreen SDL (lx35's way onto the real
  GPU) has no swapchain at all, so the swap's pass never ran in any earlier test; a headless **sway** (wlroots,
  `WLR_BACKENDS=headless`, GLES2 on the RX 5700 XT, a private `XDG_RUNTIME_DIR`, no window on the user's desktop)
  gives the game a Wayland surface whose Vulkan swapchain RADV presents (FIFO while loading, immediate in the game).
  Headless weston 16 hung the game's FIFO present after its mode change.

Each frame's world area (the middle 60%, rows and columns sampled) was measured for mean, saturation and spread, and
flagged when gray and flat, or when it differed from both neighbours while they agreed with each other (a one-frame
glitch). The player's own `gta_sa.set` was used throughout (effects quality very high, frame limiter off).

| run | renderer | GPU | size | limiter | capture | deaths | frames | flagged |
|---|---|---|---|---|---|---|---|---|
| plain | GL | llvmpipe | 800x600 | settings | sync | 1 | 300 | 0 |
| plain | GL | RADV offscreen | 2560x1440 | off / on | sync | 2 | 600 | 0 |
| plain | Vulkan | RADV offscreen | 2560x1440 | off / on | sync | 2 | 600 | 0 |
| plain | GL | RADV offscreen | 2560x1440 | off | async | 1 | 2500 | 0 |
| rocket, molotov | GL | RADV offscreen | 2560x1440 | off | async | 2 | 2400 | 0 |
| CJ's house (area 3) | GL | RADV offscreen | 2560x1440 | off | sync, async | 2 | 1200 | 0 |
| plain | GL, Vulkan | RADV, sway | 2560x1440 | off | async (window) | 2 | 2400 | 0 |
| plain, rocket, molotov, after the fix | Vulkan | RADV, sway | 2560x1440 | off | async (window) | 3 | 3600 | 0 |

Not reproduced: about 13,600 frames over 15 runs (13 clean deaths), none gray. (Two more async runs were lost to a full
`/tmp`.) The CJ's house runs don't reach a clean death: the hook's kill inside the intro mission's interior restarts the
intro's text and puts the player outside before the death, so a death in an interior is still untested.

**One real fault found reading the code**, Vulkan only: the swap's pass samples the back buffer (`Present`), and the
next frame's first draw into it, the camera's clear, had no barrier against those reads. `BeginRendering` waits for an
image's earlier reads only when its `sampled` flag says it was sampled, and `Present` never set it for the back
buffer; the next frame is a later submission, which nothing else orders after the swap's pass. A GPU may then clear
and start drawing the next frame while the swap's pass still reads the back buffer, and present a frame showing the
next one's clear colour (the sky's, gray-blue by day) and part of its world. `Present` now marks the back buffer
sampled, so `BeginRendering`'s barrier (fragment shader to colour attachment output) is recorded before the next
frame's clear. Neither the swapchain runs before nor after showed such a frame, so this may not be what the player
sees, and GL has no such gap (its swap's blit is ordered by GL itself).

**Still open** (#4741 stays open): the player's report doesn't say how CJ died or where. A screenshot or a short
recording of a gray frame, the death (shot, explosion, fall, drowning, in a car, in an interior), and whether it
happens on Vulkan as well as GL would point at the next place to look.

The matching builds are unchanged (port code only).
