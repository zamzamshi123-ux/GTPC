# 2026-11-23: #3750 (pch2) the precompiled header's list, header by header: it stays as it is

**Done:** the maintainer asked for the list to be settled one header at a time, keeping only the changes that both the
function order and the `.bss` back. Measured, nothing changes in the build. The evidence, per header, is the table in
docs/decompiling.md#the-precompiled-headers-list-header-by-header. A reboot lost the first pass's scratch results
(on 739c0a5c1); everything was measured again on e157a57f5.

**Method:** each candidate list is a header given by `GTASA_PCH_FILE`. Every game unit of cl 13 (366) is compiled
under it through `build.compile_source` and measured against the matching build's map:
- *order:* its own functions out of place, as `link7.py --compare` counts them (the count less the longest run in the
  original's address order). Each unit that comes out worse is given `reorder.py --dry-run --time 120` under that
  list, so it gets its best order under that list, not the one chosen under the current list. Under the current
  list `reorder.py` finds nothing better for carctrl.cpp, Population.cpp, Wanted.cpp or TaskGangs.cpp (`--time 300`),
  so where they come out better under another list, it's the list and not the search;
- *`.bss`:* its `.bss` symbols in object order against their map addresses (the same count), and how many there are.

The reference is the current list given the same way: 827 functions out of place, 215 units in order and 2 `.bss`
symbols out of place (event.cpp's). A sweep takes 1 to 3 minutes and a dry run 5 seconds to 2 minutes a unit.

**Learned:**
- *Each of the 20 headers out:* every one but PC_PlantsMgr.h breaks its own file's `.bss`. The statics its inlines
  read go to the end of the file's plain globals whatever the definitions' order. In Timer.cpp the 13 that Timer.h's
  accessors read come after `bSlowMotionActive` and `bSkipProcessThisFrame`, which the original has last (b7cb88,
  b7cb89) and nothing inline reads.
- *The order says the opposite for Timer.h, Streaming.h and AnimManager.h*, and by one function each for Clock.h,
  FileMgr.h, Draw.h, TxdStore.h and ColStore.h:
  - Timer.h out gives 816 with no unit worse;
  - Streaming.h out gives 821;
  - AnimManager.h out alone gives 771: carctrl.cpp 35 to 24, Population.cpp 12 to 7, the AnimBlend*.cpp files to 0;
  - AnimManager.h out with its closure gives 759.
- *The order is for specialfx.h, CustomCarEnvMapPipeline.h and entryexits.h*, as the `.bss` is. matrix.h, which only
  specialfx.h brings in, gives 894 when it goes out with it.
- *weather.h:* out with its audio closure it gives 819, but out alone (AEWeatherAudioEntity.h kept, as Android's
  weather.h includes it) 837. Its `.bss` has nothing to say.
- *Headers put in:* 22 of the most-included headers that don't reach Camera.h, handlingMgr.h, GenericGameStorage.h or
  windows.h. None comes out better, and none frees a `.bss`: Pools.h leaves Pools.cpp's as it is, and World.h puts
  World.cpp's 0 to 1 out.
- *Whole lists:*
  - only the maths headers (Vector.h, Maths.h, Quaternion.h, matrix.h, Rect.h, Vector2D.h) give 734, 234 units in
    order, the fewest of any list; that list also puts 18 class headers' files' `.bss` out of order;
  - the current list less Timer.h, Streaming.h and AnimManager.h gives 743;
  - an empty header gives 832 with the definitions as they are.
- *What it says:* in the original, the class headers' accessors neither touched their statics first nor made their
  callers wait, and the maths headers' inlines did wait. cl 13 as build.py runs it gives every precompiled inline both
  properties at once. In a scratch `/Yc` + `/Yu` pair, a static accessor and a const member function of a value class
  wait alike. So does an inline written `__forceinline`, one defined out of the class in the header, and one that the
  `/Yc` unit calls. `/YX` (automatic precompiled headers) gives credits.cpp Stop, Start, and its `.bss` in definition
  order, so it isn't the original's way either
  ([symptom](../symptoms/2026-11-23-0053-the-order-and-the-bss-disagree-on-every-class-header-of-the-precompiled-header.md)).

**Decided:** no header's change has both kinds of evidence behind it, so src/Game/precompiled.h stays as it is, and
there's nothing to re-pay. The order's case against Timer.h is real, but so is Timer.cpp's `.bss`, and no list
satisfies both.

**Next:** find what made the original's class accessors ready at once while precompiled. It's in how the precompiled
header was made or used, not in its contents. Leads not tried:
- a precompiled header made from a unit with code after its headers, which the units reach through `#pragma hdrstop`;
- inline bodies that the `/Yc` object emits as COMDATs, which the `/Yu` units then don't compile;
- another build of cl 13 than 13.00.9466.

Whatever does it should give credits.cpp Start, Stop with Timer.h precompiled, and keep Timer.cpp's `.bss`.
