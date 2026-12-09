# 2026-11-20: fmpch, count and numbering FAKEMATCH tags re-checked under the real precompiled header (#1328)

**Done:** every FAKEMATCH tag whose reason is a count, a numbering or a temporary was tried in its plain form under
src/Game/precompiled.h (#3573). Each was tried on d77c29aaa with `try-func.py` on its whole file. One came out natural.
- **#1328, GetAIHeliToAttackPlayer (42f3c0):** Android's text with no pad. In carctrl.cpp, player.h moves from after
  World.h to right after carctrl.h, as carai.cpp's did for UpdateCarAI. That moves FindPlayerCoors's symbol number from
  22030 to 15011, and the distance's two position pointers take the original's slots with no unused locals. Every other
  carctrl.cpp function keeps its bytes, the count-fragile 430050 included. Android's carctrl.cpp lists its includes
  sorted by path, so their order isn't evidence and is free (as carai found for carai.cpp).
  - The band, read off try-func: player.h first in the file (13765) matches. So does player.h after carctrl.h with
    `extern int` pads just ahead of it: 15011, and +700 to +900 more. With pads at the top of the file, +500 matches and
    +1000 doesn't, and 22030 doesn't. That leaves about 1,200 fewer symbols and about 500 more of room ahead of player.h.
    (+600 just ahead of player.h breaks 430050, through its own window, not 42f3c0's.)

**Still differ under the real header** (bytes off with the piece removed or the plain form used, the first offset):
- **D-P probes:**
  - #2116 548680: 16 bytes at +2b6.
  - #2721 4165b0: 782 at +222, either block alone or both.
  - #2730 436540: 91 at +23f.
  - #2739 557530: 8 at +8dc with both blocks out; 8 with the first only, 4 at +912 with the second only.
  - #2740 4e0450: 15 at +5b without the block, 72 at +38 without the dead store.
  - #2748 45d760 (the dead read): 572 at +f.
  - #2751 4619c0 (the flag block): 514 at +16e.
  - #2781 45f380 (the case-5 probe): 26 at +4f1.
  - #2881 6d85f0 (the dead statement): 24 at +163.
  - #2970 575130 (the KeepIt probe): 2143, and 3 bytes longer.
  - #2674 has no probe left.
- **L pads:**
  - #1153 5435c0: 4 at +29.
  - #2101 6f7900: 76 at +ba.
  - #2104 427740: 1021 at +3a5.
  - #2345 6b9250: 1372 at +91.
  - #2351 48b590: 375 at +42.
  - #2371 6c94a0: 27 at +13e.
  - #2518: 42a630 13 at +bf, 5f0360 4 at +df8, 53fa70 8 at +79, 6c7050 1219 at +84.
  - #2671 6feda0: 16 at +2c1.
  - #3014 42de80: 734 at +39.
- **B brackets:**
  - #628 4c4f70: 3.
  - #1766: 44e790 2, 56a490 and 56ba00 9 each, 58c250 144, 6dbce0 12.
  - #1985 6afb10: 9.
  - #2011 73cdc0: 20.
  - #2055 61d0b0: 58.
  - #2302 4fee20: 26.
  - #2340 4f0000: 5.
  - #2344 4185c0: 12.
  - #2504 (Android's products): 543c90 117, 543d60 133.
  - #2735 7086b0: 2535 without the TX or Points[0] brackets, 294 without the first product's.
  - #2749 72cae0: 485.
  - #2818: 714650 differs.
  - #3091 457410: 2, also with player.h included right after pickups.h.
  - #3136 5dad00: 91.
- **I:**
  - #1691: 5da230 118 without the Delete test's `== true`; 6dd130 1069 without the cruise test's.
  - #2536: 614720 2667 without `__forceinline`.
- **Not reached by the header:** class V (#2666, #2668, #2715, #2726, #2762, #2799, #3024), #2663, #2291 and class I's C
  ones (#2167, #2316, #2462, #2547, #2864, #2892) are all in C files, which get none of the precompiled header, so
  nothing changed for them and they weren't retried.

**Learned** (docs/symptoms/2026-11-20-1109-*): apart from 42f3c0, the pieces don't follow the unit's symbol serial at
all. Top-of-file `extern int` pads of 250, 500, 1000, 2000, 4000, 8000, 16000 and 32000 left the plain form's bytes
exactly as they were in these:
- 457410 (#3091);
- 5f0360 and 53fa70 (#2518);
- 42a630 (#2518);
- 427740 (#2104);
- 42de80 (#3014);
- 436540 (#2730).

That agrees with crF's #3538 for the D-P probes: they act on their own function's C2 numbering. Their distances' callees
are inlines (GetPosition, GetCoors, FindNodePointer), not a call's symbol like FindPlayerCoors.

**Header payments** (pay's #3502/#3506, inl's #3486, dat4's PostEffects.h, cnt's #3496): left alone. They're backed, and
none of this needed them changed. Taking one out would move every fragile unit that reads its header. So whether the new
header makes one unnecessary is a count-windows.py question per unit, not a plain-form one, and I didn't map it.

**Next:** the other x-term swaps whose callee is a real call (FindPlayerCoors, FindPlayerCentreOfWorld) are worth the
same include move. None of the tags left has one.
