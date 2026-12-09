# 2026-12-03: TaskGoTo, ControllerConfig, Stats and 2dEffect on the one precompiled header (#4885, pch1)

**Done:** the four single-unit precompiled headers that replaced a FAKEMATCH form (incB's taskgoto and controllerconfig,
incA's stats, tagB's 2deffect, all 2026-12-02) are gone, with their creators (ide/pch/precompiled_*.cpp) and project
entries. The four units compile with precompiled.h again, and each gets back the unit-side form it had before:

| unit | header gone | form under precompiled.h | tag |
|-|-|-|-|
| TaskGoTo.cpp | precompiled_taskgoto.h (main + pathfind.h) | the four leading include lines (AEPedSpeechAudioEntity.h, AEPedWeaponAudioEntity.h, Physical.h, pathfind.h), as before #4807: CPathNode::GetCoors (667310) between CVector2D::operator= and CPed::GetDesireadHeading | FAKEMATCH #4416 |
| ControllerConfig.cpp | precompiled_controllerconfig.h (main + AnimBlendAssociation.h) | `#include "../Animation/AnimBlendAssociation.h"` as the unit's first line, read for its symbols only. Not #4405's old 44-enumerator enum: an include at the head of the unit numbers the header's symbols exactly where the end of the extra header's list did | FAKEMATCH #4405 |
| Stats.cpp | precompiled_stats.h (menusystem.h after tag.h) | Physical.h and menusystem.h ahead of PlayerPed.h, as before #4809: NumMenusInUse (558dc0) between GetNumTags and GetNumStuntJumps | FAKEMATCH #4425 |
| 2dEffect.cpp | precompiled_2deffect.h (main + handy.h) | the file as before #4802: the pre-tagB definition order and CEffectUserList() defined in 2dEffect.cpp ahead of CScripted2dEffects::Init. With libGTASA's definition order, RpGeometry2dEffectDestructor and PluginAttach wait only when handy.h is precompiled | FAKEMATCH #4399 |

The four FAKEMATCH issues are reopened with a note.

**Learned:**
- A header an extra `.pch` appends at the end of precompiled.h's list is, for the symbol count, the same as that header
  included on the unit's first line: the counter runs on from the `.pch` into the unit, so the symbols get the same
  numbers. Only the IL offsets differ (the header's records become the unit's own IL at its head instead of `.pch`
  records past the list), so it's a drop-in wherever the extra header was there for the count (ControllerConfig), not
  where it was there for a copy's place (TaskGoTo, 2dEffect).
- 52fe10's room is -7..+11 with the include (`count-windows.py --only Core/ControllerConfig.cpp --shifts -16:16`),
  against -6..+12 on its own header and -7..+1 with #4405's enum.

**Measured** (on origin/main d603124e1): build.py `matches` (23343eaae1b8ec10, both exes); try-func --all 0 failed;
`--nonmatching --link-only` built; check-relocation 0 bytes differ with no pointer to explain them; `link7.py
--check-response` 0; `count-windows.py --shifts -2:2 --check` passes (52fe10 -2..+2, 55a780 -1..+1); gen-ide --check
0; check-build-tools 0 problems; securom --check-tool 0.

**Next:** the other single-unit headers (building, taskattack, collision, pipes, script, entryexits), whose units
never had a matching form under precompiled.h (#4475's pchR and cen13 made them for a copy each), then the multi-unit
ones and NO_PCH_UNITS (#4885).
