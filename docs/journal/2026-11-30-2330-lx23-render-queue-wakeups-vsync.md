# 2026-11-30: Linux port: render queue wake-ups, the swap's vsync, and where the frame rate's ceiling is (lx23, #4654)

lxp's leftovers from #4645 (`2026-11-30-2130-lxp-linux-port-world-too-slow.md`), and the maintainer's question
whether 110-130 fps with the frame limiter off is too low on an RX 5700 XT.

**Done** (port code only, nothing in `src/`):

- `rq/RenderQueue.cpp`, `RenderQueue.h` (`PC:`), `glue/rwmbr_os.cpp`: the render queue's thread no longer polls with a
  30 us sleep (Android's `GraphicsThread` as it was). It waits on a condition variable (`PortRenderQueueSleep`) until
  there are commands, a flush, a finish or the kill; the main thread wakes it after each of those
  (`PortRenderQueueWake`), which costs one atomic read unless the thread sleeps. The flags it waits on are stored
  sequentially consistent before the wake and read the same way under the wake mutex, so no wake is lost. The shutdown
  keeps #4634's order (flush, kill, join), with a wake after the kill.
- `bawines2.cpp` (`PC:`), `rwmbr_os.cpp`, `window_sdl2.cpp`: the swap takes the flip's `rwRASTERFLIPWAITVSYNC`
  (PC's `psCameraShowRaster` passes it with the limiter on and on loading screens; D3D9's `_rwD3D9RasterShowRaster`
  resets the device with `D3DPRESENT_INTERVAL_ONE` for it). `SDL_GL_SetSwapInterval` on the render queue's thread:
  -1 (adaptive) where the driver has it, else 1; 0 without the flag. `GTASA_PORT_TRACE` prints the interval set.
- `osw_linux.cpp`: the frame limiter's wait (osw.cpp's loop until `1000 / RsGlobal.maxFPS` ms have gone since the
  timer's update) sleeps through all but its last millisecond instead of spinning; `GTASA_PORT_FRAMELIMITER=0|1` for
  test runs; `GTASA_PORT_RATE` also prints frames by length and an `rq:` line (flushes, finishes, the main thread's wait
  on them, the queue's thread's drawing, swap and idle time).

**Measured** (`GTASA_PORT_PLAY=1`, 800x600, CPU from /proc over 10 s of play; "before" is origin/main with only the
counters added):

| | before | after |
|---|---|---|
| RX 5700 XT (offscreen EGL), limiter on | 25 fps; 1.06 cores (main thread 99%: 60% user, 39% sys) | 25 fps; 0.24-0.30 cores (main 20-25%) |
| RX 5700 XT, limiter off | 127-131 fps; 1.17 cores | 129-131 fps; 1.15 cores |
| llvmpipe (Xvfb), limiter on | 25 fps; main 82%, queue thread 12%; 3.19 cores with llvmpipe's | 25 fps; main 20%, queue 10%; 2.58 cores |
| llvmpipe, limiter off | 41-61 fps | 49-63 fps |

The queue's thread went from 11,000-12,000 wake-ups a second (idle or not) to as many as it has work for: 75-150 a
second on llvmpipe, 600-3,800 on the RX 5700 XT with the limiter on (its drawing is short, so it sleeps between
commands). The main thread's wait on flushes and finishes went from 16-18 to 6 ms a second (limiter off, GPU).

The offscreen driver and Xvfb have no refresh to wait for: the vsync itself (interval -1/1) is untested on a real
display (no window on the user's desktop); the trace line shows what SDL accepted.

**The limiter-off ceiling is PC's own.** A temporary timer in `Idle` (not committed), RX 5700 XT, limiter off, 139-155
fps, a real second: `Idle`'s wait 862-909 ms, the game's update (`CTimer::Update` to `SetLightsWithTimeOfDayColour`)
30-34 ms, the render submission 62-95 ms (of it 18-25 ms waiting on the queue's finish), the main loop outside `Idle`
9-11 ms; the queue's thread drew 40-55 ms in parallel and swapped 0-1 ms. A frame's own work is under 1 ms (update
0.2, render 0.5); the rest is `Idle` (53e920) spinning on `MIN_FRAME_TIME` (14 ms) with
`CTimer::GetCurrentTimeInMilleseconds` (the time since the timer's last update, not a clock) against the last frame's
value of the same: unsigned, a frame shorter than the last one wraps and doesn't wait, and the next waits until 14 ms
past its own start. Frames alternate (the rate trace: ~55-88 under 2 ms and ~57-68 of 14 ms or longer a second),
about 130-150 fps on any GPU, which is the `timestep 0.700` (14 ms) of the user's log. With the limiter on it makes
PC's 30 fps (`RS_DEFAULT_MAX_FPS`) 25: frames of 33 and 47 ms. Not changed.

**The clock runs slow at high frame rates, PC's too.** `CTimer::UpdateVariables` (5618d0) adds each frame's
milliseconds to `m_snTimeInMilliseconds` and `m_snTimeInMillisecondsNonClipped` (both `uint32`) whole: the fraction of
each frame is lost, 4-6% at 130-155 fps (942-962 ms a real second here, 943-968 in the user's log), under 1% at 25 fps.
The port's timer feeds it right (`QueryPerformanceCounter` in ns, `millisecondRatio` 1,000,000). With `Idle`'s wait
taken out (an experiment, not committed) the game ran 2,900-3,000 fps and the clock 6-9 ms a real second: the wait is
what keeps PC's clock going on a fast machine.

**Left:** the vsync on a real display (the user's Wayland session); the user's dips to single digits in play
(streaming, not looked at here).
