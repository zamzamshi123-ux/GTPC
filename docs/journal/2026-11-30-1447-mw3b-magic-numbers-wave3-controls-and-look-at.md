# 2026-11-30: (mw3b) magic numbers, wave 3: the disabled-controls bits and LookAt's usual arguments (#4611, part of #4452)

## Done

Two headers no earlier subsystem agent owned get the names they were asked for. Their users outside
src/Game/Control/ are switched to them:

- Pad.h: `DISABLE_CONTROLS_CAMERA`, `_GARAGES`, `_PED_CODE`, `_SCRIPT`, `_PHONES`, `_CUTSCENES` and `_SHORT_CUT` for
  `CPad::DisablePlayerControls`' bits 0x1, 0x4, 0x8, 0x20, 0x40, 0x80 and 0x100. Neither Android nor the DWARF names
  them (the DWARF has only the accessors), so each is named after its DisableControls*/EnableControls* pair. They are
  used in the 14 accessors, Events.cpp's `& 0x20` and Camera.cpp's two `& 0x20` tests.
- IKChain.h: `LOOK_AT_DEFAULT_SPEED` (0.25f), `LOOK_AT_DEFAULT_BLEND_TIME` (500) and `LOOK_AT_DEFAULT_PRIORITY` (3),
  for IKChainManager_c::LookAt's speed, blend time and priority arguments. Each argument is switched by its position
  in the call, and only where it has that value: TaskGangs' 0.15f speeds, TaskAttack's 250 and TaskBasic's 750 blend
  times and TaskCar's 0.5f/350 stay literals. That makes 224 literals in 80 calls (Camera, Events, EventHandler,
  PedGroup, PedIntelligence, Vehicle and eleven Task files).
- Vehicle.cpp: `COMPRESSED_TRANSLATION_SCALE` (CompressedFloat.h) for DoSunGlare's `/ 128.0f` on the collision's
  compressed vertices (18 literals). It is the same 1/128 unit that CompressedFloat.h's own decompression uses. The six
  lines were over 120 columns and are now wrapped.

That makes 259 literals in 18 files, with 10 new defines and no new `#include`. Every edited line already reached its
header through the file's own include lines before the use.

## Decided

- The names are `#define`s, so they add no symbol to the count-fragile units that read Pad.h.
- DisableControlsCranes and DisableControlsFadeOut have no body in libGTASA or here, so their bits are unknown and
  are left unnamed.
- Frontend.cpp's `DisablePlayerControls = 1` stays a literal. It's #4475's claim, and it sets the whole word, not the
  camera bit.
- The calls in src/Game/Control/ (script8, script9, script13, conversations) are left to wave 3's Control agent.
