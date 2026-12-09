# 2026-11-23: #3750 (pch3) a precompiled inline waits by its place in the header, not for the end of the unit

**Asked:** how the original's precompiled header was made or used, so that cl 13 gives the class headers' accessors
no first touch in `.bss` and no wait in emission order, while the maths headers' inlines still wait (pch2's leads).

**Answer:** nothing about how it was made. The wait isn't for the end of the unit: a precompiled inline becomes
available once the unit's own IL has caught up with the inline's place in the precompiled header's IL. The class
headers sit early in our list and the maths headers' large bodies late, which is the split pch2 measured. Our units
wait more than the original's because they have less IL of their own ahead of their calls
([symptom](../symptoms/2026-11-23-0222-a-precompiled-inline-reaches-the-back-end-once-the-unit-has-compiled-as-much-as-comes-before-it-in-the-header.md)).
Nothing in the build changes: the list stays as the `.bss` says, and no project-wide setting gives the extra IL.

**Method:** scratch `/Yc` + `/Yu` pairs: a header of accessor classes, a unit calling one between plain functions,
compiled with `/Od` as well as `/O2`. Under `/Od` C2 holds nothing back, so the object's order is the order the
inlines' code reached it. Then the game, swept as pch2 did (every game unit under a list, functions out of place by
`link7.py --compare`'s count, `.bss` against the matching map), with a scratch `/FI` of a header of unused inline
functions after the precompiled one, to give every unit more IL of its own.

**Tried, from pch2's leads, on the scratch pair (none changes the order of the end-of-unit case):**
- `/Yc` through a header name, `/Yc` with no name and `#pragma hdrstop`, a `/Yc` unit with code calling the
  accessor before `#pragma hdrstop`, the unit itself as the `/Yc` unit (its inlines from the header wait too, and its
  `.bss` is in bucket order, not reversed), `/YX` (bucket order);
- `/Ob0`/`1`/`2`, `/Zi`, `/Z7`, `/Gm`, `/Yd`, `/Zm`, `/GR`, `/Gy-`, `/Os`, `/Ox`, `/G5`/`/G7`, calling conventions:
  only `/Od` changes anything, and only because it holds no caller;
- something in the unit between the call and the next function (`#pragma optimize`, `inline_depth`, `auto_inline`,
  `code_seg`, a static object, a template, a virtual class, an inline of the unit calling the accessor, a function
  static, a redeclaration, a friend declaration): nothing;
- accessor shapes (static, const member, free inline, `static inline`, `__forceinline`, out-of-class, bool and float
  returns, a class with virtuals or a constructor): all alike, except a template member, which comes at the end.

**Learned:**
- With 30 one-line functions after the caller, the precompiled inline comes after the 13th: it waits for an amount of
  the unit's IL, not the end. Bigger functions, inline bodies the unit parses (called or not) and, a little, `/Zi`
  bring it sooner; comments and line lengths don't. What the header has ahead of the inline delays it, in proportion
  to those bodies' IL; what's after it doesn't. Several come in the header's order whatever order they're called in.
- In the `/Yu` compile the precompiled inline never passes C1XX's end-of-definition routine (1042a0c1) or its IL
  writer (104246ea); C2.DLL opens the `.pch` itself (wine's relay trace). Found by hooking C1XX.DLL with a scratch
  logger (pch3's `hook.py`, `trace.py`, `chain.py`).
- credits.cpp: Stop, Start as it is; with General.h, Pad.h or handy.h included as well it's Start, Stop, the
  original's order, Timer.h still precompiled.
- The whole game (828 out of place, 215 units in order, 2 `.bss` symbols out of place on 520f3321a):
  - 30 unused inline functions per unit: 818, the same units better as with Timer.h out (credits.cpp, audiozones.cpp,
    Lines.cpp, worldscan.cpp, restart.cpp), `.bss` unchanged;
  - Timer.h out: 819, with Timer.cpp's `.bss` 0 to 4; Timer.h out with the 30: 815, so with a little more IL of its
    own per unit Timer.h's case is three functions;
  - 100: 809 (Matrix.cpp 8 to 3, TaskBasic.cpp 23 to 18, TaskJumpFall.cpp 9 to 4, TaskPartner.cpp 4 to 0), 16 worse;
  - 300: 842, the AnimBlend*.cpp files to 0 as with AnimManager.h out, 56 worse, among them the units ordered under
    today's timing (Camera.cpp 68 to 77, fx.cpp 0 to 11, TxdStore.cpp 0 to 10).

**Not done:** a uniform pad would be invented code and moves the count-fragile functions, so it's a measurement only.
Where a unit waits, what the original's unit had ahead of the call that ours lacks is the lead: an include Android's
file has, a function still in asm or in an `_overlay` file. That's unit by unit, with backed includes only.
