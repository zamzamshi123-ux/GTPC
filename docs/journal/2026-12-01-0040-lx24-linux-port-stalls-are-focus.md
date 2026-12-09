# 2026-12-01: Linux port: lx23's Xvfb stalls and the user's single-digit fps are the window losing the focus (lx24, #4681)

lx23 saw two hangs on Xvfb while measuring #4654 (#4669) and left them: the logo movie stalling unless a key was sent,
and the game drawing nothing about 30 s into play with its main thread idle while Return keys were sent. And the
user's own logs (`portrun-game3.log`, `portrun-game5.log`, RX 5700 XT on Wayland, before #4669) have `GTASA_PORT_RATE`
lines of 7.6, 6.5, 1.6, 33 and 2.2 fps.

**Not a missed wake-up.** #4669's condition variable was the first suspect. Neither hang came back, with or without
it (origin/main before #4669, and lx23's branch), on Xvfb/llvmpipe and on the RX 5700 XT offscreen:

- no input: the logo ends at 15.40 s of movie time and the titles at 88.80 s (their lengths, 15.37 and 88.79 s), in
  every run, both builds;
- lx23's recipe (Return Return at 12 s, 100 s after), Return every 3 s through play, the limiter on and off, four
  games at once on a loaded machine: 4.3 minutes of play in each of four runs (one of them the old main), 11.3 minutes
  in one more (678 rate lines), and the final runs below; never a gap in the rate lines.

The wake-up itself reads right: the main thread stores the flag (sequentially consistent) and then reads
`queueSleeping`; the queue's thread sets `queueSleeping` under the mutex and then reads the flags, so one of them sees
the other.

**What gives both signatures: the window losing the focus.** osw.cpp's WinMain draws nothing while `ForegroundApp` is
false (`WM_KILLFOCUS`): it sleeps 100 ms a turn, the game's loop (and the keys' skip tests) don't run, and
`WM_ACTIVATEAPP` pauses a movie. Back in focus, `CGame::InitAfterLostFocus` opens the pause menu. The port's loop is
the same (`osw_linux.cpp`). Reproduced on Xvfb by giving the focus to another X client's window (ImageMagick's
`display`) through xdotool:

- in play: no frame for as long as the other window has the focus, the Return keys doing nothing; all threads'
  backtraces (gdb) at the stall: the main thread in `Sleep(100)` in `main` (WinMain's), the render queue's thread in
  `PortRenderQueueSleep` with nothing queued, the CD stream's reader waiting for a request. lx23's "main thread
  idle";
- in the logo: away from 3 to 12 s, a Return at 8 s ignored, the movie (its clock the sound's play cursor) paused and
  played on, ending at 15.40 s of movie time.

How lx23's window lost the focus isn't known (no window manager: the X focus follows the pointer), and its logs have
no trace of it: the port didn't print focus changes. `GTASA_PORT_TRACE` now does (`SDL2: focus lost`, `gained`;
`xvfb-check.py` shows the `SDL2:` lines), so the next stall will say if it's this.

**The user's dips are time away, not slow frames.** `GTASA_PORT_RATE` was counted only in play frames: with the window
away no line is printed, and the first after it covers the whole time away as one "second" of a few frames, the game
clock stopped (clipped; the unclipped one runs). Each of the five lines has the game clock at 0-75 ms. Reproduced:
6 s away gave `4.4 fps, game clock 99 ms (unclipped 999)`, 3 s `10.2 fps, game clock 305 ms (unclipped 999)`; the
user's first was `7.6 fps, game clock 75 ms (unclipped 997)`, followed by the menu opening (`SDL2: mouse free` and the
save slots' reads: `InitAfterLostFocus`'s). The rate trace now says `rate: the window was away 4.5 s (no frames
drawn while it is, as on PC)` and starts its second again.

The menu itself doesn't dip. On the RX 5700 XT (SDL's offscreen driver, limiter off, `GTASA_PORT_PLAY`), keys from a
test pad file: entering the pause menu 117-142 fps in the second it happened in, the menu 141-152, the stats page,
the map page (with its 12x12 radar sections loaded at once, `LoadAllRequestedModels`) 145-151, leaving it 113-126;
no frame of 100 ms or more in the menu. The user's seconds of play (game clock over 500 ms) never went under 77 fps (game3 100-156, game5 77-172).

**Long frames, measured** (frames of 100 ms or more, now printed by the rate trace with the main thread's waits):

| where | frame | waited on the render queue | on the CD stream | read |
|---|---|---|---|---|
| RX 5700 XT, play's first seconds | 132-235 ms | 0-4 ms | 0-5 ms | 42-82 reads, 3.8-4.9 MB |
| RX 5700 XT, the intro cutscene's end | 159-209 ms | 0 ms | 0 ms | none |
| llvmpipe on a loaded machine (load 30-47), play | 100-400 ms | 90-395 ms | 0 ms | 0-2 reads |

The first two are the main thread's own work: the files are in the page cache (5 ms for 4.9 MB) and the GPU isn't
waited on, so it's the game loading models and textures it asked for at once (the scene's `LoadAllRequestedModels`),
as PC does; one frame each, not seen in the user's lines. The third is llvmpipe drawing on the CPU, the main thread
waiting for the queue's thread to finish the frame: the test machine, not the port.

**Done** (port code only; the matching builds are untouched):

- `osw_linux.cpp`: the focus trace; the rate trace's window-away line; its long frames (real time between frames, as
  the time step is 0 in the menu and clipped in play) with the render queue's and CD stream's waits, counted in
  `RenderQueue.cpp`'s `Flush`/`Finish` and `cdstream_linux.cpp`'s `CdStreamSync`/`CdStreamRead` while
  `GTASA_PORT_RATE` is set (`platform.h`'s counters).
- `window_sdl2.cpp`, `rwmbr_os.cpp`: test pad files take `key <SDL key name> <0|1>` (an SDL key event pushed, for runs
  on a GPU with no X server to send keys through) and `screenshot <file.ppm>` (the next frame's back buffer).
- docs/linux-port.md: both.

**Verified** (the final build; `GTASA_PORT_PLAY`, no input unless said; each in a bwrap sandbox with its own `/dev`, no
udev, a private `/tmp` and no network, Xvfb on a free display of 200 or more), 13.7 minutes each, a stall watch
ready to take gdb backtraces after 15 s without a rate line:

| run | movies (movie time at the end) | play | rate lines | stalls | frames of 100 ms or more |
|---|---|---|---|---|---|
| Xvfb, llvmpipe | 15.40 s, 88.80 s | 11.4 min | 686 | none | 370: 121 ms on average, 112 of it waiting on the render queue |
| Xvfb, Return every 3 s | 15.40 s, 88.80 s | 11.4 min | 681 | none | 573: 153 ms, 140 of it on the render queue |
| RX 5700 XT offscreen, limiter off | 15.40 s, 88.80 s | 11.8 min | 708 | none | 3: 133-195 ms at play's start, 0-3 ms waits |

The llvmpipe runs shared the machine with other agents' (load 25-47): their slow frames are llvmpipe's drawing. The
GPU run's slowest second was 55 fps.

**Left:** what took lx23's window's focus; the focus trace will show it if it happens again.
