# 2026-11-15: the order of VC6's split reloads, read from C2 (vc6sched)

**Done:** found what orders the two reloads that keep 749f70 `RpClumpClone` and 7ffff0 `_rwD3D9ImageFindFormat` 2
instructions off, and checked the rule with two logging hooks. The rule is in symptom 2026-11-15-0910. I also
checked the "one turn" note on 763310 with #2594's hook. Notes only: no function matches with a natural form.

- The scheduler (sim6 and the log) gives both reloads priority 81920 (height 2, plus the memory-read bonus) in a region
  of their own, so it keeps them in insertion order. So it isn't a dependence, a latency or the operand order. It's IL
  order, and the inserter is the colourer's split pass. 10744286 splits the spilled ranges in ascending range number,
  and 10706474 inserts each edge's 612 loads before the block's end in ascending number of the new ranges.
- Range numbers are recycled from a LIFO free list (1070637F, 107068F2). At the start of colouring that list holds the
  unused constant temporaries, let go in bucket order (symbol number mod 64). The variables take those numbers in
  symbol order. In RpClumpClone, clump gets clumpTKList's 4 and the status gets atomicTKList's 2, so the status reloads
  first.
- Predicted and confirmed: moving DestroyClumpCamera's bucket below the TKLists' (5 to 20 pad declarations), or
  swapping the TKList externs, matches RpClumpClone. 1 and 3 pads don't. Android's function order (DestroyClumpLight
  and DestroyClumpCamera after the light extension callbacks) gives bucket 37, still 2 off. Nothing was applied: the
  SDK file's real declarations are unknown, so a pad would be a count lever with no evidence behind it.
- 7ffff0: same pass. Image is the first tracked symbol, and height (the eleventh) gets a new, higher number, so image
  always loads first. Its helper is already FAKEMATCH #2547.
- 763310 `PlaneSectorStreamRead` IS rotation. Arm 1 picks lea eax and flags ecx, and arm 2 lea edx and flags eax. The
  SDK uses eax/edx in both arms, so each arm has one more round-robin turn between its `&version` lea and its flags
  load. An RWERROR in each arm puts its pick after the flags load, because the error block is walked later (77).
- Not reached in the time: skind3d9.c's loops (7c78a0's remaining gap is a store order, so scheduling) and
  d3d9convrt.c:357.
- IDA: `mcp__ida__decompile` was unreachable (no bridge endpoint), so I decompiled my copy through execute_python.
  Kit and notes: `~/.cache/gtasa-pc/ida/vc6sched/` (ldhook.py logs 612 loads, rnghook.py logs range new/free; both
  patch only the worktree's logging C2 and restore it).
