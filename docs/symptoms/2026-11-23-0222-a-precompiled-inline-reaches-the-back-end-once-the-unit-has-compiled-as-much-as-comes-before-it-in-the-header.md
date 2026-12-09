# A precompiled inline reaches the back end once the unit has compiled as much as comes before it in the header

Family: tools

**Symptom:** a function that calls an inline of the precompiled header comes out after functions defined below it,
"held back for a header inline" (docs/symptoms/2026-11-22-2046-*), and the order evidence says a class header such as
Timer.h wasn't precompiled while its file's `.bss` says it was
(docs/symptoms/2026-11-23-0053-*). Both are one effect, and it isn't the end of the unit (pch3, on 520f3321a).

**How it works:** the `/Yc` compile writes IL for every inline body of the header, called or not, in the header's order,
into the `.pch`. A `/Yu` compile doesn't write those again: C2.DLL opens the `.pch` itself and takes its inlines'
IL alongside the unit's own, a precompiled inline becoming available once the unit's own IL has caught up with the
inline's place in the header's IL. The caller is held (under `/O2`, to inline it) until then. Under `/Od`, which
holds nothing, the object's order shows it directly:

- `A1` calling the header's first inline, then one-line functions: the inline comes after 13 of them, about 1.3 KB of
  the unit's IL. With 4 or 12 statements a function, after 9 or 5. Comments, blank lines and long lines don't count;
  `/Zi` adds a little (one function sooner).
- Inline bodies the unit parses itself count, called or not: ten classes with an inline member each before `A1` make
  the inline come right after `A1`. 300 plain globals or declarations count for one function.
- What comes before the inline *in the header* delays it, by its inline bodies' IL: 1, 2, 4 small inline functions
  ahead of it delay it by 0, 1, 3 functions, larger ones by 2, 4, 9. Anything after it in the header doesn't matter.
  With the unit's ten classes, the header's 1st to 4th accessors come at once, the 5th to 12th after 2 to 6 more
  functions, in the header's order whatever order they're called in.
- So a small unit (pch2's and ord3's scratch pairs, credits.cpp) ends before anything is available, which is why every
  precompiled inline looked held to the end.

**Measured on the game:** credits.cpp comes out Stop, Start; with General.h, Pad.h or handy.h also included (none of them
precompiled) it comes out Start, Stop, the original's order, Timer.h still precompiled. Every game unit given a header of
30 unused inline functions after the precompiled one (scratch `/FI`, `sweep.py` in pch3's folder): 828 functions out of
place to 818, the same units better as with Timer.h out of the list (credits.cpp, audiozones.cpp, Lines.cpp, worldscan.cpp,
restart.cpp) and no `.bss` symbol moved. 100 functions: 809 (Matrix.cpp 8 to 3, TaskBasic.cpp 23 to 18, TaskJumpFall.cpp
9 to 4, TaskPartner.cpp 4 to 0). 300: 842, the AnimBlend*.cpp files to 0 as with AnimManager.h out, but the units whose
definitions were ordered under today's timing (Camera.cpp, fx.cpp, TxdStore.cpp) worse.

**What it means for the original:** no setting or way of making the precompiled header was needed. The class headers'
accessors sit early in the header (Timer.h, Clock.h, FileMgr.h, Draw.h, TxdStore.h and Streaming.h come before anything
reaches Maths.h), so a unit with a little more of its own code gets them at once, while the maths headers' bodies, which
come later and are large, stay late: the "class headers don't wait, maths headers do" of pch2's table. The original's
units had more of their own IL ahead of their calls than ours: more includes of their own (Android's credits.cpp has
two more), and every function we still keep in asm or another file is IL the unit doesn't have.

**Try:** for a function held back for a precompiled inline, look at what the original's unit had ahead of it that ours
lacks: an include Android's file has, a function still in asm or in an `_overlay` file, a definition order. A uniform pad
isn't a fix (invented, and it moves every count-fragile function); it only shows the effect. The header's list stays as
the `.bss` says. Each function decompiled into a unit adds IL, so a unit's held-back functions can move as it's completed.

**Not for every unit (pchm, #3750).** For 17 units no IL of their own was found to release the waits, and `/Yu` of
an empty precompiled header does, with the same bytes and `.bss`. Matrix.cpp's 12 out of place go to 2. So those
units look built with a precompiled header that held none of the game's headers, a per-unit setting the build doesn't
have
([11-25-0139 (empty header)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).
