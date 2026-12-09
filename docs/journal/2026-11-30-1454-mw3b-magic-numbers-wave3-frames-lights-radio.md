# 2026-11-30: (mw3b) magic numbers, wave 3: fake vehicles' frames, light flags and radio histories (#4611, part of #4452)

## Done

Three headers that no earlier subsystem agent owned get the names they were asked for, and their users switch to them:

- HierarchyIds.h: the DWARF's `FAKE_HELI_*` (NULL 0, CHASSIS 1, TOPROTOR 2, REARROTOR 3, TAIL 4, TOPKNOT 5,
  SKID_LEFT 6, SKID_RIGHT 7, MAX_FAKE_HELI_NODES 8) and `FAKE_PLANE_*` (NULL 0, CHASSIS 1, FRONTWHEELS 2, REARWHEELS 3,
  PROPELLER 4, MAX_FAKE_PLANE_NODES 5). These are HierarchyIds.h:22's anonymous enum in libGTASA's arm64 DWARF, after
  the trains'. They are defines, like the helicopters', quads' and BMXs' before them. VehicleModelInfo.cpp's
  fakeHeliIds and fakePlaneIds use them (10 ids).
- 2DEffect.h: `CLightAttr::m_flags`' bits, `LIGHT_FLAG_*`, named from what CEntity::ProcessLightsForEntity does with
  each one: the corona's LOS check, neon fade, only-from-below and white core (RegisterCorona's parameters), the fog
  effect (bits 1-2 hold a FOGEFF_ value), day and night, flicker, fast and slow blink, and directional. They are used in
  Coronas.cpp (18 literals) and in FileLoader_overlay.cpp's text light reader, which clears the fog-on bit when
  fog-always is set (2).
- AERadioTrackManager.h: `RADIO_MUSIC_TRACK_HISTORY_SIZE` (20), `RADIO_IDENT_HISTORY_SIZE` (8),
  `RADIO_ADVERT_HISTORY_SIZE` (40) and `RADIO_DJ_BANTER_HISTORY_SIZE` (15). They are used in the four history arrays'
  declarations and definitions, the reset loops, the repeat checks and the Add*ToHistory shifts, where the shifts'
  `19`/`7`/`39`/`14` become `SIZE - 1` (21 literals).

That makes 51 literals in 6 files, with 34 new defines (no enumerator) and no new `#include`. Every edited line
already reached its header through the file's own include lines before the use.

## Decided

- Neither Android nor the DWARF names the light flags or the history depths, so they're marked `// real name unknown`.
  Bit 0x8 has no name: PC never reads it (Android tests it in ProcessLightsForEntity).
- The radio arrays' first dimension, 14, stays a literal. It is `NUM_RADIO_STATIONS`, but AERadioTrackManager.h doesn't
  include RadioStations.h, and adding an include risks copy order. The .cpp keeps 14 as well, to match its header.
- specialfx.h's `MAX_NUM_BULLET_TRACES`/`MAX_NUM_USER_3DMARKERS` and Stats.h's `MAX_STAT_MESSAGES` were already in
  main, and no literal is left for them outside src/Game/Control/ (replay.cpp).
