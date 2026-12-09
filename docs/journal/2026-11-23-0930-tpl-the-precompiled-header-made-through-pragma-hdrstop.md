# 2026-11-23: #3750 (tpl) the precompiled header made through `#pragma hdrstop`

**Asked:** why savegame_overlay.cpp's CRadar::Load and CEntryExitManager::Load come out in the first pass after
nam's #3884, where the original holds them to the second (5d53c0, 5d55c0), and a fix with evidence.

**Found** ([symptom](../symptoms/2026-11-23-0700-a-pool-member-a-precompiled-inline-uses-is-instantiated-in-the-pch-and-its-callers-stop-waiting-where-the-originals-wait.md)):
- Both call CPool<CEntryExit>::GetSlot, which entryexits.h's `GetEntryExit`, an inline of the precompiled header,
  calls too. With `GetEntryExit` only declared, savegame_overlay.cpp has 0 of 77 out of place: the `.pch` had the
  instance, so the unit's later callers stopped waiting for it. Moving entryexits.h last in the list, GetSlot in-class,
  Pools.h and cover.h added to the list: still 2.
- A scratch `/Yc` + `/Yu` pair (scratchpad tpl's `mini.py`): with `/Yc` of the header's name, the instance comes out
  once the unit's IL has passed the whole header's (20 small classes after the inline push it past 30 functions), and
  a caller after that is in place. With `/Yc` of no name, of a unit stopping at `#pragma hdrstop`, the instance is the
  unit's, compiled at its end, and every caller waits. The `/Yu` side doesn't matter (`/Yu` of the name with `/FI`
  works with either). The accessors' timing and the `.bss` (pchbss's `S`) are the same either way.
- The game with classes of one inline function at the end of the precompiled header, to see the effect alone: 1,200 of
  them give the same two units' changes (and Sprite.cpp 0 to 1, a pad's side effect).
- The original's objects say its instances weren't in its `.pch`: entryexits.cpp's end-of-pass batch of
  CPool<CEntryExit> copies (43edc0 to 43eeb0) has GetSlot (43ee20) with GetEntryExit's copy after it (43ef00);
  ColStore.cpp's (410550 to 410610) has GetSlot<ColDef> (410570), then IsValidSlot's (410660); streaming.cpp's has
  GetSlot<TxdDef> (4081d0) among the CPool and CLink copies. Ours had none in entryexits.cpp and the other two near
  the top of their objects, where instances from the `.pch` come.

**Tried (on branch tpl-pch-hdrstop-wip, not merged):** build.py makes the precompiled header with `/Yc` and no name from `#include "precompiled.h"` and `#pragma
hdrstop` (`PCH_UNIT`, in the cache key), bss-order.py the same, and gen-ide.py's precompiled units are `#pragma
hdrstop` with no through-header (VS.NET 2002 itself not tried). Every function's bytes are the same, but the 18
symbols the instances took in the `.pch` left every unit's numbers 18 short (`il-dump.py`: Stats.cpp's
ConstructStatLine 14109 to 14091, TheText 29370 to 29352), which broke 430050, 51b850, 55a780 and 5f8180. Paid in the
precompiled header itself, so every unit gets the same 18 back: Android's loadingscreen.h's `m_nChunksToLoad`,
`IsPaused`, `Paused` and `SetChunksToLoad` (7), weather.h's five `Stored_` statics (10) and tag.h's
`CreateTagPipeline` (1; its `RenderCB` would have been 2 more). pointlights.h's two forward declarations cost nothing.
With them every named symbol of a unit has main's number again (il-dump.py, StencilShadows.cpp's 655 all equal), and
the four match, but StencilShadows.cpp's RenderStencilShadowVolumes (710d50) then differs (three loads in another
order): its window under the new header is a top-of-file shift of -32 to -4 or +7 to +21 from there, so something
unnamed (a temporary's number, the unit's own instances) moved it. ColTriangle.h with Android's CSerializedColTriangle
(+15, read by StencilShadows.cpp and train.cpp only) comes after the symbols that matter and doesn't fix it.

- The windows around that state (`count-windows.py --shifts -10:2`, against a matching build of main, the new header
  and the 18 in): 710d50 matches only at -10 to -4, while 4e6f60 needs 0 or more, 5f8180 -1 or more, 55a780 -0 or +1,
  52fe10 -1 to +1. So no shift for every unit works, and 710d50 needs a payment of its own, ahead of the symbols that
  matter to it: StencilShadows.cpp's own includes (Sprite.h is read by no other fragile unit, but Android's Sprite.h
  only has `~CSprite()` more, too few for +7 to +21 or -4 to -32).

**Counts** (`link7.py --compare`, the build not matching for 710d50's 6 bytes): 817 to 814 functions out of place
(savegame_overlay.cpp 2 to 0, ColStore.cpp 3 to 2, nothing else); no function's bytes change but 710d50's.

**Left:** savegame_overlay.cpp's two and ColStore.cpp's LoadCollision, which the change gives, wait on a backed
payment for StencilShadows.cpp's 710d50 (a shift of +7 to +21, or -4 to -32, ahead of Sprite.h's TempBuffer
externs), with the 18 in the precompiled header. The branch has build.py's `PCH_UNIT`, bss-order.py, gen-ide.py's
units and the three headers' declarations.

**Learned:** how the precompiled header is made decides where a class template's instances come from: through a
header name the `.pch` has them, through `#pragma hdrstop` each unit does. The original's end-of-pass batches of pool
copies are the evidence, and a uniform loss of symbols in the `.pch` is paid once, in the `.pch`, for every unit.
