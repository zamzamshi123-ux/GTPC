# 2026-12-01: Linux port: the window keeps answering the compositor through the fades and loading (lx34)

The user, on Hyprland (Wayland, RX 5700 XT, Vulkan, windowed 2560x1440): after the selection window, the desktop
said "gta_sa is not responding" (#4742).

**Cause.** The port reads SDL's events only in `MessageLoop`, which runs where osw.cpp's WinMain loop and PC's few
`MessageLoop` calls run it. PC's title fades (`GS_START_UP`: two titles of 50 + 1 + 200 + 50 frames each, at vsync),
the fade in and out around `GS_INIT_ONCE`/`GS_INIT_FRONTEND` and the loading screens (`CLoadingScreen::NewChunkLoaded`'s
`DisplayPCScreen`) draw with no message loop. On the user's log, game state 0 lasted about 9 s. A Wayland compositor
pings each client (`xdg_wm_base.ping`); SDL answers only while it pumps, and Hyprland calls a client that misses its
pings not responding.

**Fix** (port code only, `port/linux/`; no `src/` change, the matching builds untouched): `PortWindowKeepAlive` reads
the window system's events into SDL's queue (`SDL_PumpEvents`) if none were read for 100 ms, on the thread SDL's video
was initialised on only. It is called at each present (`psCameraShowRaster`) and every 100 ms of a main-thread wait on
the render queue's thread (`OS_SemaphoreWait`, now a 100 ms timed wait in a loop), which covers a swap that blocks and
the backend's pipeline builds. The events wait in SDL's queue for `MessageLoop`, as Windows' messages wait for
`PeekMessage`: the game sees them at the same points as before. No event thread (SDL2 reads events only on its video
thread). `$GTASA_PORT_TRACE` prints gaps of 200 ms or more between pumps and the longest at the end, counted from the
selection window's close.

**Numbers** (1.0 s pings through a proxy in front of a headless weston that injects `xdg_wm_base.ping` and times the
pong, as Hyprland's check does; Xvfb runs with the trace; llvmpipe/lavapipe, 800x600 windowed, in bwrap, through the
movies into play):

| run | before: longest gap | before: longest pong | after: longest gap | after: longest pong |
| --- | --- | --- | --- | --- |
| weston, GL ES 2 | 4708 ms (loading, state 8); 4153 ms (title fade out, state 6); 1977 ms (state 0) | 3961 ms | 125 ms | 101 ms |
| weston, Vulkan | present never returns (below): no pump at all | 1 of 195 answered | the same stall | 109 ms (194 of 194) |
| Xvfb, GL ES 2 | 1663-5114 ms (state 0) | - | 129 ms | - |
| Xvfb, Vulkan | 2140 ms (in play: lavapipe's pipelines, the main thread in `Finish`), 1441 ms (state 0) | - | 207 ms (RenderWare's start, before the first `MessageLoop`) | - |

**Learned:**

- Vulkan on a headless weston (noop or pixman renderer, lavapipe, Mesa 26.3) stalls at the first FIFO present after
  the window is shown: the queue's thread sits in `poll` in the WSI and the main thread in `Finish` forever, before and
  after this change (with it, the window still answers every ping and SIGTERM's quit waits in SDL's queue). GL ES 2 on
  the same weston runs. Not looked into further; Hyprland presents (the user's log shows 59 finishes a second).
- Hyprland-style pings can be tested on weston with a small Wayland proxy (the client's `wl_registry.bind` of
  `xdg_wm_base` gives the object to ping; the injected serials' pongs are dropped before weston sees them). The game
  opens three connections (SDL's, then two of the drivers'), so the proxy must take more than one. Its socket path
  must fit `sun_path` (108 bytes): the scratchpad's is too long, a folder under `$XDG_RUNTIME_DIR` works.
- `bwrap` doesn't pass `timeout`'s SIGTERM on to the game: run `timeout` inside the sandbox.
