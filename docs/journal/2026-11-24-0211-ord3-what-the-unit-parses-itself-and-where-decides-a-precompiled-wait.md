# 2026-11-24: #3750 (ord3) what the unit parses itself, and where, decides a precompiled inline's wait

**Asked:** the third pass on function order: the waits that AnimManager.h's closure brings (player.cpp 12, Matrix.cpp
12, TaskAttack.cpp 40, Collision.cpp 10, Weapon.cpp 9, pickups.cpp 10, the AnimBlend*.cpp files). Find why a header
after the inline delays it (ord2's CompressedFloat.h lead), then apply the rule.

**Baseline:** #4017's tip (265c855a7, then on main as 39eb2fe3d), `matches`, `link7.py --compare` 529 of 11810 in 131
objects; pch3's `sweep.py` 516 in the game's cl 13 units.

## Notes as I go

- player.cpp, with the list up to Streaming.h precompiled: 1. Adding CompressedFloat.h gives 11. A copy of it with
  every name given a Z prefix gives 1, because player.cpp still parses the real one. So the cause isn't
  CompressedFloat.h's bodies being in the header. Precompiling a header the unit includes takes its bodies out of the
  unit's own IL, wherever it sits in the list. Scratch pair (`/Od`): a unit including 12 inline bodies gets the
  precompiled inline after 5 fillers. With those 12 precompiled after it instead, it gets it after 12, the same as with
  none.
- Scratch pair at `/O2`, 60 or 100 fillers:
  - The caller defined after 3 or 8 fillers comes out last. After 12 or more it comes out in place.
  - With `<math.h>` ahead of the inline (its 45 C++ bodies; VC7's MATH.H skips the 528-635 overloads under
    `_MSC_EXTENSIONS`), it comes out in place after about 45 fillers, 20 to 30 larger ones, or about 30 unused inline
    bodies at the top.
  - A second caller further down doesn't release the first. The end pass is in definition order, as reorder.py
    models it, which also explains AnimBlendHierarchy.cpp's apparent mid-file release.
  - A caller 50 or 80 fillers in comes out in place when it calls the precompiled inline directly. It comes out at the
    end when it calls it through an inline of a header the unit includes first.
- player.cpp in the game, with unused 5-statement inline bodies as an extra `/FI` after the precompiled header: 8, 30,
  40, 50, 60 and 70 bodies give 12 or 11, 85 gives 1, a cliff. 100 bodies included after `#include "player.h"` give 1,
  after `#include "Camera.h"` 12, and 200 after all the includes 12. Three large non-waiting functions
  (WorkOutEnergyFromHunger, Render, SetInitialState) moved ahead of the waiters give 16, and Process (the last) defined
  first gives 12. So the wait is decided when Camera.h brings in Placeable.h: `CPlaceable::GetPosition` calls
  `CMatrix::GetTranslate` before that is ready, and everything using it waits.
- AnimBlendHierarchy.cpp's FindSequence (2nd defined, 2nd in the original) waits for
  `CAnimBlendSequence::GetNameHashKey`. With AnimManager.h first, after Timer.h, at 5 or at 6 in the list, the
  AnimBlend*.cpp files are unchanged (3, 4, 4, 1). Ahead of it in any order are math.h, Maths.h, Vector.h,
  CompressedFloat.h and Quaternion.h. The unit's own IL is KeyGen.h and MemoryMgr.h.
- Whole-game sweeps against 516: an extra `/FI` of 8 unused bodies gives 510, 30 gives 500 (Matrix.cpp 12 to 2,
  carai.cpp 5 worse). No precompiled header gives 556, with the `.bss` 878 out of place. player.cpp (-11), Matrix.cpp
  (-10) and the AnimBlend*.cpp files (-3, -4) are better without it, and their `.bss` has nothing to say either way.
  That is a lead only: per-file flags are out.
- Tried and not kept:
  - Android's player.h includes (AnimManagerData.h, clothes.h): 12.
  - Android's include order, and Android's PC includes added, for TaskAttack.cpp, Weapon.cpp, Collision.cpp and
    Matrix.cpp: 40, 9, 10, 12, unchanged.
  - Moving CompressedFloat.h's PC collision pair (CollisionVector and its four helpers, which neither text has) into a
    header of its own outside the precompiled closure: 514 (GenericGameStorage.cpp and font.cpp -1). That isn't worth a
    new header and a change in what the count-fragile units see.

## Done

- docs/symptoms/2026-11-24-0211-*: the rule (a new finding, so in symptoms/ rather than decompiling.md).

Nothing in src/ or tools/ changes: no order, include or header move I found frees these units. reorder.py's model
already treats a function held this way as waiting on its own, and that is right for it.

## Left

- player.cpp, Collision.cpp, Weapon.cpp and pickups.cpp wait on a unit-parsed inline (Placeable.h's GetPosition and its
  kind) that calls a matrix.h inline. In our tree, about 80 unused bodies' worth of the unit's own IL ahead of Camera.h
  would free them. What the original had there that ours lacks is the open question.
- The AnimBlend*.cpp files and Matrix.cpp would need either far less precompiled IL ahead of AnimBlendSequence.h's and
  matrix.h's bodies or far more of their own. Both are better with no precompiled header, and their `.bss` can't tell.
- TaskAttack.cpp (40) doesn't respond to pads of up to 100 bodies. It waits on something else, not yet traced.

## Learned

- To find which header decides a wait, include a pad header after each include line of the unit in turn. The extra
  `/FI` pad only shows that more IL would help, not where.
- A function held behind a header inline can't be moved into place: definitions below the include don't advance it,
  and neither does a deferred function's IL.
