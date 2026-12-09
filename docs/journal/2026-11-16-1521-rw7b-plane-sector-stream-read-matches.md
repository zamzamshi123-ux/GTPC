# 2026-11-16: rw7b, PlaneSectorStreamRead matches

**Done.** `PlaneSectorStreamRead` (763310) matches rpworld.lib's babinwor.obj, with two invented parts tagged FAKEMATCH
(#2864). rw7's rothook reading (#2855) said each subtree arm needs one more round-robin turn between `lea &version` and
the flags push, which is the error block's `lea ecx`, walked between the version test and the read. The picks showed
that VC6 walks a `||` test's then-block after the read, whatever the spelling. A test with one comparison is walked in
place, so the `||` went into an inlined static helper. That put every arm's picks on the SDK object's (71 -> 53). Then
the arms' tests: each one in its arm, with the right side's test and `return planeSector;` after the if/else (29), and
asm22's empty then-arm in the left world arm (0). A `goto` into the second of two ifs gives the same bytes as the
helper. The function's first version check keeps its `||`.

**How:** a cut copy of babinwor.c (its prelude plus BinaryWorldMalloc, WorldSectorStreamRead and this function) gives
the same bytes as the whole file. With vc6rot's rothook installed (and the logging C2 restored after), each variant
printed its picks next to their source lines. The kit is in the worktree's build/rw7b (vt.py, picks.py, gen.py,
mkcut.py).

**Not done:** 759790, 754e20, 7c90d0, 7c9680 and 8149e0 were held by Almamu's asm26 (claimed 14:16Z), so they weren't
touched.
