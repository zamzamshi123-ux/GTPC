# 2026-11-30: (mw3a) magic numbers, wave 3: Control's screen scales, coronas and static frames (#4609, part of #4452)

## Done

Wave 2's follow-ups (#4605) left src/Game/Control/'s call sites to the Control agent. These switch to names already in
main:

- skeleton.h's `DEFAULT_SCREEN_WIDTH` and `DEFAULT_SCREEN_HEIGHT` for the `640.0f` and `448.0f` of the screen scales
  `RsGlobal.screenWidth * (1.0f / 640.0f)` and `RsGlobal.screenHeight / 448.0f` in script4, script10, script12,
  script13, garages, darkel and replay (32 literals), and for darkel's full-width wrap `SCREEN_SCALE_X(640.0f)`.
- script.h's `INTRO_TEXT_CENTRE_SIZE` is now `DEFAULT_SCREEN_WIDTH`: the intro text's centre size is the whole screen's
  width. Its one user, script.cpp's reset, reaches skeleton.h.
- Coronas.h's `CORONA_DEFAULT_PULL_TOWARDS_CAM` / `CORONA_DEFAULT_FADE_SPEED` in pickups.cpp's three and script3.cpp's
  one RegisterCorona call, and Shadows.h's `STATIC_SHADOW_DEFAULT_DRAW_DIST` in pickups.cpp's two StoreStaticShadow
  calls, by argument position.
- Physical.h's `PHYSICAL_MAX_STATIC_FRAMES` in carctrl.cpp's `m_nNoOfStaticFrames = 10`, which makes an interesting car
  go static at once.

44 literals and one define's value in 11 files. No new define and no new `#include`: every file already reaches the
header through its own include lines ahead of the use.

## Decided

- pickups.cpp's `RsGlobal.screenWidth / 640` stays: it's an integer division, and the float name would change it.
- pickups.cpp's StoreStaticShadow depth is 4.0f, not SHADOW_DEFAULT_DEPTH's 15.0f, and stays.
- trafficlights.cpp's coronas and shadow already use the Control agent's own names (`TRAFFIC_LIGHT_CORONA_*`,
  `TRAFFIC_LIGHT_SHADOW_RANGE`), equal to the defaults. They aren't merged here: a later pass handles duplicate names.
- entryexits.cpp already uses `ENTRYEXIT_TITLE_LENGTH` and `ENTRYEXIT_OPEN_ALL_DAY_SHUT_TIME` (#4594).
  gamelogic.cpp, roadblocks.cpp and conversations.cpp have no `640`/`448` screen scale left.
- Long lines are re-wrapped at 120 columns.
