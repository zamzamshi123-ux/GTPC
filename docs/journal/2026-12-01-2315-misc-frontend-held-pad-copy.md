# 2026-12-01: Frontend.obj's held CMousePointerStateHelper() ahead of GETTIMEINMILLISECONDS (#4475)

**Done:** Frontend.obj's last copy out of order is in place. Frontend.cpp's existing `text.h` and `Pad.h` lines move
ahead of `Frontend.h`. Every function's bytes are unchanged, and `.bss` is the same.

**Why:** both copies are header bodies that cl 13 holds to the end of the unit:
- `CMousePointerStateHelper()` (574330, Pad.h) is held by its call to the later `Init` (#4262's FAKEMATCH).
- `GETTIMEINMILLISECONDS` (574340, Frontend.h) is held by the precompiled `CTimer::GetCurrentTimeInPauseMode` it
  reaches past its own offset.

Held bodies come out in the order the unit parsed them. Frontend.h was first, so its body came out first, where the
original has the constructor first. Reading Pad.h ahead of Frontend.h puts the constructor first. `text.h` stays
ahead of Pad.h, because the original's copies of its inlines (572d70-572d80) come before Pad.h's (572d90). With Pad.h
alone moved first, those two copies go out of place. The include order is fitted to the original's layout (the
maintainer's 2026-11-28 12:43Z ruling), and the comment says so.

**Not changed:** #4262's tag. libGTASA's DWARF declares the constructor at Pad.h:71 with no `DW_AT_artificial`, so it
is user-declared, and has no code for it or for `Init` (:72) in any unit. A user-declared empty in-class body is held
only by a reference to a later body. `Init` is the one later member of the class with no code, so `{ Init(); }` is
the only in-class form the DWARF and PC's copies allow. That narrows the tag but doesn't give the text.

Kit and numbers: zsrv's `fm/misc/` (scratch `s/fe`, gate run `r/g/fe1`).
