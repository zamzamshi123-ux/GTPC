# 2026-11-30: (mlfa) magic numbers, Core: Main, Game, LoadMonitor and the start-up values (#4543, part of #4452)

## Done

Part of the "left in Core" list of #4543 (mcore's #4573, #4591, #4598 did the rest):

- Main.cpp, 7 `#define`s at the top of the unit (Main.cpp doesn't read Main.h): the sniper's and rocket launcher's
  scope borders (`SCOPE_CLEAR_HALF_WIDTH`, `SNIPER_SCOPE_CLEAR_HALF_HEIGHT`, `ROCKET_SCOPE_CLEAR_TOP/BOTTOM`), DoFade's
  `LOAD_FADE_IN_TIME` and `FADE_RECT_MARGIN`, Idle's `MIN_FRAME_TIME`. DoFade's `Fade(3.0f, 1)` and `Fade(0.0f, 0)` take
  the DWARF's `CCamera::FADE_IN` / `FADE_OUT`.
- Game.h, 6 `#define`s (`GAME_*`): the CD stream's channels, the streaming time past which a frame skips the
  population's update and the random cars, the stencil shadows' light direction, the tidy-ups' texture and index buffer
  counts.
- World.h: `WORLD_MAX_PLAYERS` (2), CWorld::Players' size, for Game.cpp's and Init_overlay.cpp's player loops.
- Draw.h: `INITIAL_FOV` (120.0f) and `INITIAL_LOD_DISTANCE` (500.0f); Clock.h: `CLOCK_DEFAULT_MS_PER_GAME_MINUTE`
  (1000). CGame::Initialise and Init_overlay.cpp's copy of it both use them.
- LoadMonitor.h, 10 `#define`s (`LOADMONITOR_*`): the history and graph sizes (the two member arrays use them), the
  four peak levels, EndFrame's second and restart gap, the high and medium levels. EndFrame's `movevec *= 50.0f`
  (a speed per step to per second) takes Timer.h's `TIMER_STEPS_PER_SECOND`.

All names are invented and marked `// real name unknown` (Android has the literals). About 50 literal sites in 9
files, 27 new `#define`s. No new `#include`: every name is in a header the unit reads before its use.

## Decided

- Left: Main.cpp's `version_number = 78` (PC-only, nothing says what it counts), the colour components and alphas,
  `PI / 360.0f` (degrees to half-angle radians), the z-buffer fixes' 0.25f and 2^24, `4.0f / 3.0f`,
  SetMotionBlurAlpha(150) and the blur types 0 and 2 (no names for the blur types).
- cutscenecamera.cpp goes with the Camera PR (its count needs Camera.h).
- Main.cpp's `ScreenRect.left = -5.0f` becomes `-FADE_RECT_MARGIN` with an int define, as the right and bottom edges
  add an int `5`: the constant converts at compile time, the same bytes.

## Gates

build.py `matches` (23343eaae1b8ec10; normal as config), try-func --all 0 failed, `--nonmatching` built (0 C4005),
check-relocation: 0 bytes unexplained, 0 alignment lost.
