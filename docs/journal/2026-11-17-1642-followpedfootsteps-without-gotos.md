# 2026-11-17: ControlSubTask without its gotos, and #3051 measured

**Done:** `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090) matches without the two `goto done;` and the label
#2691 tagged. Both early-return paths now fall through, and the end tests `newTaskType != CTaskTypes::TASK_NONE` before
the abort. The full build matches, and all 64 functions of TaskSeekEntity.cpp still compare clean.

**Learned:**

- An early return that only exists to return the variable unchanged can become a fall-through to a test cl folds,
  when those paths are exactly the ones that leave another variable at its start value (`symptoms/`).
- #3051 (CVector inlines outside Vector.h) can't simply move: `FromCross`'s body in Vector.h is +5 symbols and
  `operator*(const CVector &, const CVector &)` +7 in every unit after it (`il-dump.py`, Stats.cpp), and that flips
  51a740, 51b850, 52fe10, 55a780 and 5f8180. The numbers are on the issue, which stays open.

**Next:** the other goto-to-the-last-return workarounds may take the same form.
