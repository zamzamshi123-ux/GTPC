# 2026-11-25: symptoms from the empty precompiled header units, the callee-below fix and the written-out inline (doc50)

**Done:** I wrote up the #3750 work since doc49's #4114: two merged PRs, a research result with no PR, and an audit
with no PR.

- ordr #4113: a fresh reorder.py search after #4110 (TaskGangs.cpp 3 to 1, batextur.c 3 to 2), and TaskPolice.cpp's
  held CreateSubTask freed by writing `GetColModel(int)` out at the call (3 to 2). 206 to 202.
- aud57 #4115: the audit of ordc's #4112 found it right and fixed its lead: `CIdleCam::Process` above the
  `CIdleCam::Run` it calls held Process_FollowPed_SA a pass. Camera.cpp 20 to 16, 202 to 198.
- pchm (#3750 comment 7148791932, no PR): 17 units come out in the original's order with `/Yu` of an empty
  precompiled header, the same bytes and `.bss`. That's 206 to 168 if build.py gets a per-unit setting.
- aud56 (no PR): the audit of ordw's #4110 found all five moves match libGTASA's DWARF, re-derived by DIE offset.

The branch is on main 13fd8d428 (#4116, cite1's line-cite pass, in). Every line of ours I cite was read there, and
the two that predate #4115 are pinned to cb01368eb. libGTASA's and Android's lines are marked as theirs: libGTASA's
TaskPolice.cpp:1311 (an inlined `GetColModel(int)`, read in aud56's dump) and AnimManager.h:150, and Android's
Camera.cpp:2073/2213 and AnimManager.h:109/136, read in ../gtasa-android. The unit list and the `.bss` counts come
from pchm's sweeps (`sweep-empty.txt`, `sweep-nopch.txt`: 268 and 22 units with `.bss` changed, 59 worse, 5 that
don't compile), and the addresses from config/functions.csv.

New files (`2026-11-25-0139-`):

- **empty `/Yu` (tools):** the 17 units in three sets, the totals, the bytes and `.bss` checks, what other headers
  do, why a global switch is out, Matrix.cpp's last 2, the exact compile lines, and what it means for the
  maintainer's decision (#3736): evidence for a per-unit setting, not a change.
- **callee below (order):** Android's order can define a function above a same-file callee where the original had it
  below. aud57's candidate table and the rule to check that before blaming a header inline. ordr's
  `femalePartsOffset` lead was wrong.
- **written out (order):** a caller held by a waiting in-class inline comes out in place with the inline's body
  written out at the call. It's readable, so no tag, and it only pays where the original didn't hold the caller.

Extended:

- 11-24-2353 (DWARF table): aud56's audit (GetAnimBlendAssoc in the class is a correction of #679's copy of
  Android's text; Pool.h's literal layout would cost about 30 symbols per reader; the top include in ModelInfo.h;
  TaskPolice's 3 as the cost of a correct header) and ordr's re-check (the flips left are cross-class name
  collisions).
- 11-24-1400 (Android's order): the count history 278, 215, 206, 202, 198; the definition-order search used up; not
  every function in Android's order.
- 11-25-0016 (scoring statics): FollowPed_SA's wait found, and ranking on all three measures (order for progress,
  exact address as the finish line).
- 11-22-2046, 11-23-0222, 11-24-0211 (precompiled inlines): pointers to the empty `/Yu` units. pchm qualifies 0222's
  "no setting was needed" for those 17.
- 11-24-1647 (rooms): #4113 and #4115 left every room as it was.

**Learned:**

- Android's order is a strong lead, not the original's text: check each move for a function above its own callee.
- What #3750 has left is mostly waits on precompiled inlines, and for 17 units the evidence points at the build
  setting rather than the source.

**Decided:** pchm's result is written as evidence for the maintainer's build decision. Nothing in tools/ changes here.

**Next:** the maintainer's call on a per-unit precompiled-header setting. Matrix.cpp's `SetRotate(const CQuaternion &)`,
held in the original and not in ours. Camera.cpp's held block from ProcessShake to Process_DW_PlaneCam3, which runs
across the count-fragile functions.
