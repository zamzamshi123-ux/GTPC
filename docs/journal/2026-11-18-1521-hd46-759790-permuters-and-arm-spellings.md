# 2026-11-18: hd46, 759790: three permuters and the arms' spellings (notes only)

**Done:** `_TriStripStripTris` (759790, #346) is still a draft at 88 / 36. I ran three permuters side by side for
about 85 minutes, about 22,000 variants each. The bases were the draft, the pass-top if/else select and the chain
assigning cacheOffset. The mutations were hd32's natural ones plus hd44's select and `bestSize = 0` moves, scored by
masked count first and raw count second. I also compiled each spelling of the chain's inner if/elses on all three bases.

**Learned:**
- None of the permuters got below its base (masked / raw): 36 / 88 for the draft (the if/else run reached it in its
  first step), 40 / 83 for cacheOffset. About a third of each run's variants scored exactly the base.
- The plain if/else already compiles to the exe's `setg al; inc eax` and `setle al`. The `<=` if/else with swapped
  arms gives the same bytes. Every expression form compiles alike, also to setg/inc and setle, and is worse: 99 / 39
  on the draft. Those forms are `(a > b) + 1`, `1 + (a > b)`, `(c <= d)`, `!(c > d)` and the ternaries. They move the
  pass-top select (the 3 takes ebp), not the zero or currentAttempt. `b < a` is 131 / 75, and Android's `> 1` for
  `>= 2` is 95-100 / 48-52.
- The exe copies the first inner if/else's setg tail into both arms of the last EDGEAVAIL term, whose value is in
  eax. hd42's forced results don't list it among what's left, so it most likely follows the colouring.
- libGTASA's DWARF types match ours. cacheOffset has no location there, which doesn't decide between the two chain forms.

**Decided:** notes only. Nothing beat 88 / 36, so no source change and no tags.

**Next:** the region property hd42 found is still open. The source permuter has nothing more to find on these bases.
