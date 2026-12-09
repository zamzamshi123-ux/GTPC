# The order and the `.bss` disagree on every class header of the precompiled header, not only Timer.h

Family: tools

**Symptom:** a header whose inlines read its class's statics has to be in the precompiled header for its own file's
`.bss` to come out as the original's (docs/decompiling.md#a-real-precompiled-header), and has to be out of it for the
functions that call those inlines to come out where the original emits them, as cl 13 compiles a precompiled
header's inlines after all of the unit's own functions (docs/symptoms/2026-11-22-2046-*). ord3 found it for Timer.h
(credits.cpp's Start); measured header by header (pch2, on e157a57f5), it's the same for each class header the order
says anything about.

**Measured:** every game unit (366) compiled under each list given by `GTASA_PCH_FILE`, against the current list (827
functions out of place, 215 units in order, 2 `.bss` symbols out of place), and each unit that comes out worse given
`reorder.py --dry-run` under that list. The table, per header, is in
docs/decompiling.md#the-precompiled-headers-list-header-by-header.
- *Taken out, each header but PC_PlantsMgr.h breaks its own file's `.bss`*: the statics its inlines read go to the
  end of the file's plain globals whatever the definitions' order (Timer.cpp: the 13 that Timer.h's accessors read
  come after `bSlowMotionActive` and `bSkipProcessThisFrame`, which the original has last and nothing inline reads).
- *Taken out, Timer.h, Streaming.h and AnimManager.h each put more functions in place* and, with each worse unit's best
  order, leave next to none worse: Timer.h 827 to 816 with none worse, Streaming.h 821 with only Matrix.cpp 1 worse,
  AnimManager.h alone 771 (carctrl.cpp 35 to 24, Population.cpp 12 to 7, TaskJumpFall.cpp 9 to 2, the AnimBlend*.cpp
  to 0). Under the current list `reorder.py` finds no better order for carctrl.cpp, Population.cpp, Wanted.cpp or
  TaskGangs.cpp, so it's the list, not the search. Clock.h, FileMgr.h, Draw.h, TxdStore.h and ColStore.h each put one
  function in place.
- *The maths headers' inlines do wait in the original:* only Vector.h, Maths.h, Quaternion.h, matrix.h, Rect.h and
  Vector2D.h precompiled gives 734 (53 units better, 13 worse, 234 in order), the fewest of any list; the eight headers
  that don't reach Maths.h give 1001 (#3842).
- *A precompiled inline both doesn't touch and waits; an inline of the unit's own headers both touches and doesn't
  wait.* In a scratch `/Yc` + `/Yu` pair, a static member accessor and a const member function of a value class wait
  alike, `__forceinline` or defined out of the class too, with or without the `/Yc` unit calling them. `/YX` gives
  credits.cpp Stop, Start and its `.bss` in definition order.

So the original's class accessors neither touched first nor made their callers wait, and its maths inlines waited.
No list gives both with cl 13 as build.py runs it: no header's change is backed by both kinds of evidence, and no
header that isn't in the list now comes out better put in (Placeable.h 920, General.h 854, World.h 836, ...).

**Try:** keep the list (src/Game/precompiled.h) as it is: it's what the `.bss` and the count-fragile payments are
fitted to. What's open is what made the original's class accessors ready at once while precompiled: a difference in
how its precompiled header was made or used, not its contents. Leads not tried: a precompiled header made from a
unit with code after the headers that the units then reach through `#pragma hdrstop`; inlines whose bodies are
emitted in the `/Yc` object as COMDATs that the `/Yu` units then don't compile; another build of cl 13 than
13.00.9466.
