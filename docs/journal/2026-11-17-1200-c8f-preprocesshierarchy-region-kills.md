# 2026-11-17: 4c8e60 PreprocessHierarchy matches through its region kills (c8f)

**Done:** found which kills cut 4c8e60's zero, and matched the function (FAKEMATCH #3036).

**Learned:**
- The kills that cut the zero between the assoc test and the 0x2 test come from cl 13's per-range region kills,
  not from `colour_insert_kill_tuple`. The chain is colour_after_pick_drop_neighbours, then
  colour_insert_region_kills (1074ea54), then sub_1074F745, then sub_1074F4A1, then sub_107271B3. The group path
  needs 100 or more blocks as well as 3 or more dropped ranges, so a function under 100 blocks always takes the
  per-range path.
- How a region grows (symptom 2026-11-17-1200): a region carries the registers no tuple has used since it began. A
  block that starts a region gets a kill at its end, and doesn't flood, if any successor is already in an earlier
  region. In 4c8e60 the first skip's `continue` put the latch in the first region, so the assoc test's own
  `continue` edge stopped its block from flooding.
- A `goto` to a label at the end of the loop body keeps that edge apart until after colouring, at no cost in code.
  Its own copy of the increment on the first skip, which is cross-jumped after the frame is laid out, gave tv884
  the one more frame reference that `frame-model.py whatif` called for.

**Kit:** helpers/c8f/ has newkhook.py, f745hook.py and f4a1hook.py on top of splithook and killhook, plus srun.py
and rv.py. Kill callers are listed in nearmiss/kills.txt.
