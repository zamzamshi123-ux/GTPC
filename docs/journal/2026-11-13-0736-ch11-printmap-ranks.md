# 2026-11-13: CMenuManager::PrintMap's two products in numbers (ch11)

**Done** (#181, Game/FrontEnd/Frontend.cpp): `CMenuManager::PrintMap` (575130) read with the commute log; code
unchanged, its comment gains the numbers.

**Learned:** the section loop's CRect has four products of a stretch's front-end temporary and a converted index kept
in one of C2's temporaries. Here they're `$T$1034` (rank 8140) against tv1528 (7e00), `$T$1032` (8100) against tv1536
(8000), tv1543 (81c0) against `$T$1030` (80c0) and tv1550 (8380) against `$T$1028` (8080), so the last two load the
index first (`fld [mem] / fmul st(1)`), which is the 16 bytes the draft is longer by; the loop-alignment jump after
them follows from the length. The original has the stretch first in all four: its C2 temporaries there were numbered
1537 or lower (13 fewer ahead of the last), or its front-end ones 1053 and up (25 more symbols ahead of them).

**Next:** look for what the original has less of ahead of the loop that C2 gives temporaries to (shared conversions,
common subexpressions among the map's corner computations), rather than for unused locals: with StretchX/StretchY
returning new_size the count of unused ints no longer moves it (scr's note). The legend block's slots are a separate
difference (ch1's note).
