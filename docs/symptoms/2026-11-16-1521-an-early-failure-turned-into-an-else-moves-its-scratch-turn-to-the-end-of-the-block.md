# An early failure arm turned into an else moves its scratch turn to the end of the block

Family: locals

**Symptom:** from one point on, every scratch register (eax/ecx/edx) of a big switch is one round-robin turn off the
original's, and the picker log (scratch13's rothook) shows the original needs one more pick between two blocks where
nothing in the draft's code lies, while the picks just before them already agree. Each failure arm that ends in a
shared call (`pNextSubTask = CreateSubTask(TASK_FINISHED, pPed); break;`) is cross-jumped into a stub after colouring,
but its own `mov reg, ebx; push reg` pick was made where the arm was walked.

**Try:** move an early failure arm whose pick sits ahead of the gap, writing `if (!ok) { fail; break; } ...rest` as
`if (ok) { ...rest } else { fail; break; }`. The arm is then walked after the rest, so its pick leaves the early spot
and lands at the end of the block. If the early spot also needed it, count the turns on both sides: in
`CTaskComplexEnterCar::CreateNextSubTask` (63e990) that one move took 44 masked instructions to 8, and the rest was
which FINISHED stub each FINISHED-only case reached, set by writing those cases as separate bodies in a given order
(the second jump table's slots). A redundant copy of the test (both forms at once) is folded before colouring and
changes nothing; duplicating a block that makes no scratch pick changes nothing either.
