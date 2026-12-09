# 2026-11-23: #3750 (inc) units held back by a precompiled inline, and Android's includes

**Asked:** pch3's lead, unit by unit: for each unit with functions held back by a precompiled inline, add the includes
Android's file (or libGTASA's DWARF line table for that compile unit) has and ours lacks, keeping a change only if the
functions out of place go down with the bytes unchanged.

**Baseline** (078818b57): `link7.py --compare` 845 of 11810 functions out of place in 147 of 470 objects; pch3's sweep
over the game's cl 13 units 828 in 141 units, 2 `.bss` symbols out of place.

**Method** (scratch tools in scratchpad/inc/tools, lost on reboot):
- `cufiles.py`: each libGTASA compile unit's line-table file names (pyelftools over
  `../gtasa-android/lib/armeabi-v7a/libGTASA.so`).
- `incdiff.py`: for each unit, Android's direct `#include "..."` lines and the DWARF CU's game headers, mapped to our
  headers by name, less our unit's closure and the precompiled header's.
- `trial.py`: adds those includes (after the include that comes before it in Android's file), compiles the unit with no
  cache and counts its own functions out of place and its `.bss` symbols.

**Found so far (scratch, on 078818b57):**
- *Includes added after the unit's own change almost nothing.* Android's direct includes that ours lacks (53 units),
  with the DWARF CU's game headers (70), with the includes of Android's copies of the unit's headers (97), and 14
  stand-in classes replaced by their real header: only osw.cpp (3 to 2, Ped.h, which libGTASA's line table for osw.cpp
  names) and script5.cpp (2 to 0, AudioEngine.h) move. script5.cpp's gain is AudioEngine.h bringing handlingMgr.h
  (through AEVehicleAudioEntity.h) ahead of Camera.h, which also moves `_MIN_HORIZONTAL_ACCEL` behind handlingMgr.h's
  constants in its `.bss`, against the original's (84ad20): rejected. After ModelInfo.h it keeps the `.bss` and gains
  nothing. 2DEffect.h and GenericGameStorage.h don't compile in most units (windows.h's MoveMemory and GetTickCount).
- *The same includes ahead of the unit's own* (`--top`) move many units: Collision.cpp 11 to 6, player.cpp 13 to 2,
  TaskGangs.cpp 14 to 7, TaskBasic.cpp 23 to 18, TaskJumpFall.cpp 9 to 4, TaskPartner.cpp 4 to 0, roadblocks.cpp 1 to
  0, and some worse (Ped.cpp 21 to 26, TaskCarAccessories.cpp 3 to 15), several with the `.bss` moved. So it isn't the
  amount of IL alone: what counts is the IL ahead of the unit's own header inlines that call a precompiled inline.
  Collision.cpp gets the 6 from TaskAnims.h, Ped.h or TaskCar.h at its top, not from Camera.h's place.
- *Pads:* 30, 60, 80 four-statement inline functions or 100, 300, 1000 one-accessor classes ahead of the unit
  (scratch `/FI`): user.cpp to 0 at 80 functions or 100 classes, Matrix.cpp 8 to 2, TaskPartner.cpp to 0 and
  TaskJumpFall.cpp 9 to 2 only at 300 classes; Pad.h's 66 accessors after the unit's includes do nothing for
  TaskPartner.cpp.
- *Android's header-level includes in our headers* (`hdrapply.py`: 112 lines in 53 headers outside the precompiled
  header, at Android's place in each): every unit swept, 828 to 828 with two units not compiling (TaskPolice.cpp,
  TaskThreatResponse.cpp): TaskPartner.cpp 4 to 0, TaskCar.cpp 4 to 10, TaskCarUtils.cpp 2 to 6,
  TaskCarAccessories.cpp 3 to 4, no `.bss` moved. Events.h's, player.h's, Ped.h's, TaskCar.h's or TaskSeekEntity.h's
  additions alone don't give TaskPartner.cpp's 0. Nearly all those headers reach count-fragile units (Ped.h, Entity.h,
  Placeable.h, player.h all 14), so this would be a large payment for a loss: not done.

**Done:** osw.cpp includes Ped.h, which libGTASA's line table for osw.cpp names (Android's file is the mobile one and
reaches it some other way): 3 to 2 of its 88 functions out of place, its `.bss` in the same order, `reorder.py
--dry-run` finds no better order. `link7.py --compare` on 5a57f7856: 843 to 842 functions out of place, 147 of 470
objects out of order before and after.

**Learned:** the symptom
([2026-11-23-0530](../symptoms/2026-11-23-0530-androids-includes-dont-bring-held-back-functions-forward-what-comes-ahead-of-the-units-own-headers-does.md)).
A held function waits on IL that comes ahead of the unit's own header inlines it calls, not on the unit's IL as a whole;
added includes come after those headers and give nothing. Our include orders are already Android's, so neither its
lists nor the DWARF say what the original parsed ahead of them. And: compare a trial's `.bss` order, not only its count
(script5.cpp).

**Left:** the 828. What would move them is IL ahead of the unit's own headers, which no backed include gives today.
Leads: the functions still kept in another file than their own (the `_overlay` files), whose IL the original's unit had
ahead of later functions; and which of our headers' inline bodies the original had elsewhere (the original's header
chain, not Android's). Not tried: the fragile units' trials beyond oop (Camera.cpp's only DWARF candidate is 2DEffect.h,
which doesn't compile there; carctrl.cpp's Gangs.h and train.cpp's DWARF headers change nothing).
