# 2026-11-30: Linux port: the render queue's thread stops at RenderWare's close; #4601's crash was at the exit (lx12, #4601)

**Root cause:** not a race in play. The crash came after the window was closed: `xvfb-check.py` sends SIGTERM after
`--seconds`, and lx10's 90-second runs at about 27 frames a second closed the game at 2,400-2,700 frames, where the
crash looked like one "a minute into play". The port's `main` runs `rsRWTERMINATE` and then `PortWindowDestroy`, which
deletes the GL context. Nothing stopped RWMBR's render queue thread, which still had the context current and the
shutdown's queued commands to run (`CGame::Shutdown` and RenderWare's close free every model: thousands of
`rqVertexBufferDelete`s), so it called `glDeleteBuffers` in a deleted context: SIGSEGV on the queue's thread. The main
thread then reached `return 0` and the exit often won the race with the crash handler, so the log had "signal 11 in
game state 9" (sometimes with no backtrace) and `xvfb-check.py` still printed `exit: 0`. Android doesn't have it: its
`osw.cpp` flushes and kills the queue after `rsTERMINATE`, and its OS layer owns the EGL context beyond that.

How it was found: a temporary registry of live vertex and index buffers in `RQBuffer.cpp` showed no buffer deleted
twice nor any delete of an unknown one, while the crash still came (so not `ImplArrays`' bookkeeping); markers around
`rsRWTERMINATE` and `PortWindowDestroy` then put the "signal 11" after the context's deletion on two runs out of two
(one ended 139, one 0). The AddressSanitizer build didn't start: sdl2-compat couldn't load SDL3 under it.

**Done:**

- `_rwOpenGLClose` (RwEngineClose, empty before; `PC:`) calls the glue's new `PortRendererClose`: it flushes the
  queue, stops its thread (`KillGraphicsThread`, joined) and leaves the queue single-threaded, so what RenderWare
  queues after the close (`RwEngineTerm`'s destroys) runs at once on the main thread, which takes the context.
  `PortRendererOpen` after a close keeps that queue. Nothing in `src/`; the null renderer has no `_rwOpenGLClose`.
- `xvfb-check.py` fails a run whose log has a crash's `signal` line, even if the game then exited 0.
- docs/linux-port.md's renderer section says how the queue stops; #4601's line there is gone.

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, frames counted by
`GTASA_PORT_SCREENSHOT` (in play llvmpipe draws only about 5 frames a second here, so 5,000 frames takes about 11
minutes):

- before: 4 of 6 runs of 200-280 s printed "signal 11 in game state 9" at the close, after `PortWindowDestroy` (two
  with markers: exit 139 and exit 0); the 60-second runs (still in the intro's cutscene) didn't;
- after: five runs, every one exit 0 with no `signal` line: 25 minutes past frame 9,000 (on main before #4618), three
  of 15 minutes past frames 6,000, 5,000 and 5,000 (on main with #4618), and one of 16 minutes past frame 6,000 on
  the PR's head (main with #4628);
- the `-DGTASA_PORT_RENDERER=null` build still builds; matching gates (nothing in `src/`): build `matches`, both exes
  23343eaae1b8ec10, normal exe equal to config/gta_sa_normal.sha256, try-func `0 failed`, non-matching `built`,
  check-relocation 0 bytes with no pointer, link7 `--check` 0, count-windows `--shifts -2:2 --check` OK, gen-ide
  `--check` OK.

**Left:** the crash handler's backtrace is lost when another thread exits the process first (it only `_exit`s on its
own thread); nothing else found on the queue's shared fields (`flushQueue`, `renderPointer`, `mainPointer` are read
under the mutex or by one thread).
