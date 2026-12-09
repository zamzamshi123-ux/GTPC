# 2026-11-29: #3751 (wgv) TaskCar's Vehicle.h in place; Heli, Entity, AEDataStream and AEStaticChannel_PC have no backed form

**Asked (maintainer, cpo7's packages #3751 7260354499):** WP-G, the generated members in AEDataStream.cpp
(`ISequentialStream()` 4dc480, `IStream()` 4dc5a0) and AEStaticChannel_PC.cpp (`??_G` 4f1020); WP-V, copies-only
include lines for Vehicle.h's copies in TaskCar.cpp (`UsesTandemSeating` 63a010) and Heli.cpp
(`SetMatrixForOrientation` 6c4130), and PtrList.h's in Entity.cpp (`CPtrListSingleLink::Remove` 533610).

**Answer:** one of the five lands (TaskCar). The other four have no form in reach of their packages' levers; each
one's bound is below.

## Landed: TaskCar.cpp

The original's run is `CTaskComplexEnterCar::SetMoveState` (63a000, TaskCar.h), `CVehicle::UsesTandemSeating`
(63a010, Vehicle.h), then GetTarget (63a030, TaskGoTo.h) and the rest. Ours read Vehicle.h only after
TaskCarAccessories.h, so its copy came after 63a100. I moved `#include "../Vehicles/Vehicle.h"` up between TaskCar.h and
TaskGoTo.h, and the copy comes out at 63a010's place.

On its own that move changed TaskCar.obj's `.bss` (the build stopped matching at 852140-8521e0 and 86e66c). Vehicle.h
reaches handlingMgr.h before anything reaches Camera.h, so handlingMgr.h's header constants (HEADER_CONST_1_50,
GAME_ACCELERATION_CONST, G_fGravity...) were defined ahead of Camera.h's MIN_HORIZONTAL_ACCEL, and that turned the
unit's `.bss` around. Moving `#include "../Core/Camera.h"` up just ahead of Vehicle.h keeps the definition order and
the `.bss` that main has (it was MIN_HORIZONTAL_ACCEL first in main too). Moving handlingMgr.h ahead didn't help, because
Camera.h still came after it. Both lines are moves, not additions, and they're untagged with a layout comment
(the user's ruling on a specific include fitted to the original's layout).

| main 06c982972 → this branch | copies out of order (seq2) | LINK 7 image, bytes differ (patched) | `.text` in place |
|-|-|-|-|
| measured | 177 → **176** (TaskCar.obj 1 → 0) | 30,674 → **30,480** (29,128 → 28,934) | 0x425284 → 0x425315; objects laid out 827 → 828 |

After merging main 253ebc2c3 (#4381, #4383, #4384): 174 copies, image 28,415 bytes differ (26,869 patched), `.text`
in place 0x4257ea, 830 objects laid out, bssdump 0 of 473 against 06c982972's.

These stay the same: the bytes (build `matches`), bssdump (0 of 473 objects differ), `.rdata` and `.data`. TaskCar.cpp
has no count-fragile function, and no header changed.

## Not landed

- **Heli.cpp, `SetMatrixForOrientation` (6c4130): this is a bound for the precompiled header.** The original has it
  ahead of weather.h's `IsSandStorm` (6c4170) and `HeliSearchLight()` (6c4180). weather.h is in our `.pch`, so
  IsSandStorm keeps its precompiled key, and a unit-side Vehicle.h body can't come ahead of that key. Vehicle.h right
  after Camera.h, and Vehicle.h as the unit's first line, both still give IsSandStorm first. So the original either
  read weather.h after Vehicle.h, outside the `.pch`, or had Vehicle.h's bodies ahead of it. That's evidence for the
  open weather.h ruling (pchz, doc75), not something an include line can do.
- **Entity.cpp, `CPtrListSingleLink::Remove` (533610): there's no include-line lever.** The four list copies come out
  in one held round in PtrList.h's definition order. Ours is Add S, Add D, Remove S, Remove D. The original's is
  Add S (5335e0), Remove S, Add D (533670), Remove D (5336b0): each list's Add and Remove are together. Only PtrList.h's
  own body order can change that, and the package keeps PtrList.h as it is. Lead for a header package: in
  libGTASA's DWARF (`defsites.py`, both ABIs) the lists' Add and Remove are declared next to each other (PtrList.h:97/98
  and 115/116). Their bodies' rows aren't in the line table (every call to them is inlined), so where each body was
  defined is unproven.
- **AEDataStream.cpp, the interface constructors: there's no backed form.** The original's three `8b c1 c3` copies are
  at 4dc1b0 (before FillBuffer), 4dc480 (between AddRef and the destructor) and 4dc5a0 (after `??_G`). Nothing refers to
  any of them. Our chain from the constructor (defined first) comes out a level per round: IUnknown() at the constructor's
  slot in pass 1, ISequentialStream() after `??_G`, then Release, IStream() and the constructor. That's rpl's
  nested-generated rule, one level deeper. The original's layout fits a constructor defined between AddRef and the
  destructor, *plus* a separate first user of IUnknown() alone at the top of the file. Then IUnknown() is out at the top,
  ISequentialStream() is written in pass 1 at the constructor's slot, and IStream() leads pass 2. Measured
  (scratch, unit compile): with only the constructor moved there, IUnknown() goes to 4dc480's slot and 4dc1b0's slot is
  empty. That's no better, and a top-of-file IUnknown user would be invented. Renaming the three rows can't help either:
  they're byte-identical, so LINK's image depends only on the slots.
- **AEStaticChannel_PC.cpp, `??_G` (4f1020): cpx's bound stands.** The original holds SynchPlayback and Service a pass
  behind `??_G`. They call nothing defined later. UpdateStatus, ConvertFromBytesToMS and GetCurrentPlaybackPosition are
  AEAudioChannel.cpp's out-of-line functions, and RequestFade is external. They're the unit's only
  `CTimer::GetTimeInMilliseconds` users, so the hold is the precompiled Timer.h inline's place. sim4's rules don't
  change that: R1 is for an in-class `~X` and this destructor is out of class; R2/R5 need a waiting anchor, and the
  constructor (the anchor) is first and in place; R6 doesn't apply to own functions.

Kit: scratch `wgv/` (cpo7's measure.sh/gates.sh/seq2/s2obj/bssdump, rpl's unit.py, mv.py), backed up in
~/.cache/gtasa-maintainer/wgv/.
