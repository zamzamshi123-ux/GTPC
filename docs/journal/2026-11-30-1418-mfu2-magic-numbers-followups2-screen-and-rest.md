# 2026-11-30: (mfu2) magic numbers, wave 2 follow-ups: screen scales and the rest (#4605, part of #4452)

## Done

Wave 2's subsystem PRs named these values in their own headers and left other subsystems' call sites as literals.
These are the remaining call sites outside Vehicles, Objects, Peds, Task and Weapons:

- skeleton.h (#4573): `DEFAULT_SCREEN_WIDTH` and `DEFAULT_SCREEN_HEIGHT` for the `640.0f` and `448.0f` of the screen
  scales `RsGlobal.screenWidth / 640.0f` and `RsGlobal.screenHeight * (1.0f / 448.0f)` in hud, Radar, MenuSystem,
  loadingscreen, specialfx, TxdLoad and AERadioTrackManager (142 literals), and for hud's full-width wraps and the
  intro text's right/bottom offsets (`640.0f - ScriptTextAtX`).
- Pad.h (#4573): `PAD_STICK_RANGE` for watercannon's `/ 128.0f` and osw.cpp's `padX1 * 128.0f` joystick values;
  `PAD_STICK_MAX` for event.cpp's keyboard-driven stick values `128` / `-128`.
- Physical.h (#4573): `PHYSICAL_GRAVITY` in FileLoader_overlay's object buoyancy constants.
- Coronas.h and Shadows.h (#4582): `CORONA_DEFAULT_PULL_TOWARDS_CAM` / `CORONA_DEFAULT_FADE_SPEED` in Fire.cpp's four and
  fluff.cpp's three RegisterCorona calls; `STATIC_SHADOW_DEFAULT_DRAW_DIST` in Fire.cpp's StoreStaticShadow.
- 2DEffect.h (#4584): `ENTRYEXIT_OPEN_ALL_DAY_SHUT_TIME` for FileLoader_overlay's `shutTime = 24`.

178 literals in 13 files. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- protCheck.cpp's `SetWrapx(640.0f)` stays: the unit doesn't reach skeleton.h.
- Fire.cpp's StoreStaticShadow depth is 10.0f, not SHADOW_DEFAULT_DEPTH's 15.0f, and stays.
- Long lines are re-wrapped at 120 columns, the ones that were already longer included.
