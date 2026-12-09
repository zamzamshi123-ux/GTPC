# 2026-11-30: (mw3b) magic numbers, wave 3: wave 2's leftover call sites (#4611, part of #4452)

## Done

Wave 2's follow-up pass (#4605) left these call sites because an open PR held the header or the file. Those PRs have
merged, so they switch to the merged names here:

- PostEffects.cpp: `DEFAULT_SCREEN_WIDTH` and `DEFAULT_SCREEN_HEIGHT` (skeleton.h) for UnderWaterRipple's
  `/ 640.0f` and `/ 448.0f` screen scales.
- Entity.cpp: `CORONA_DEFAULT_PULL_TOWARDS_CAM` and `CORONA_DEFAULT_FADE_SPEED` (Coronas.h) for the two flares'
  RegisterCorona calls in PreRender, switched by argument position.
- IplStore.cpp: `WORLD_HALF_SIZE` (World.h) for Initialise's `worldBB(-3000.0f, ..., 3000.0f)`, the same world box that
  ColStore's and entryexits' copies build.
- Camera.cpp (#4456 is closed, and no one holds the file): `PAD_STICK_RANGE` (Pad.h) for Process_M16_1stPerson's
  `fStickX/Y / 128.0f`, IsItTimeForNewcam's `stickRange` and Process_Cam_TwoPlayer's ±128 clamp of the two pads'
  summed AimWeaponLeftRight (7), and `DEFAULT_SCREEN_HEIGHT` (skeleton.h) for GetScreenRect's wide screen borders'
  `1.0f / 448.0f` (2).
- World.cpp (#4613 has merged): `PHYSICAL_GRAVITY` (Physical.h) for TriggerExplosionSectorList's `m_fMass * 0.008f`,
  the gravity a ped in an explosion that isn't standing gets on top of the blast's push (1).

That makes 19 literals in 5 files, with no new define and no new `#include`. Every file already reached the header through
its own include lines before the use.

## Left

- zones.cpp's `+ 3000.0f` (the visited-zones grid's offset, 10 cells of 600 = the world's width): zones.cpp doesn't
  reach World.h through its own includes. TimeCycle.cpp's ±3000 belongs to #4475's lc3 claim. Radar.cpp's
  `+ 3000.0f` has Radar.h's own `RADAR_MAP_HALF_WIDTH`.
- Duplicate names aren't consolidated here: COLSTORE_/ENTRYEXIT_WORLD_HALF_SIZE, RADAR_MAP_HALF_WIDTH and
  WATER_WORLD_EDGE_F vs WORLD_HALF_SIZE; PLANTSURFPROP_NUM_PLANTS vs NUM_PLANTS_PER_LOCTRI; CustomRoadsignMgr.h's
  ROADSIGN_FADE_MAX_ALPHA, which shares 254.0f's literal pool entry with ENVMAP_SHININESS_SCALE but measures something
  else (a fade's alpha, not a shininess).
- Camera.cpp's `70.0f`s stay. Some are the default FOV (Draw.h's `DEFAULT_FOV`), but others are angles, speeds or
  zoom limits, and telling them apart needs a pass of its own.
- PostEffects.cpp's `RsGlobal.screenWidth > 640` is an integer compare, so `DEFAULT_SCREEN_WIDTH` (a float) would
  change its code. skeleton/ has no 640/448 literal left outside comments.
