# Early returns as a fall-through to a test cl folds

Family: locals

**Symptom:** a function matches only with some of Android's early `return x;` written as `goto` to the last `return x;`.
Each early return is a read of `x` in its own block, so `x` gets a register, where the original keeps it in its slot and
gives the register to something else. `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090) needed two such gotos
(#2691): `pNewSubTask` took ebx and the constant 1 the original keeps there went.

**Try:** if the paths that return early are exactly the ones that leave a variable at its starting value, let them fall
through and test that variable at the end. In 695090, both early returns leave `newTaskType` at `TASK_NONE` and every
other path sets a real task type, so the end became `if (newTaskType != CTaskTypes::TASK_NONE &&
m_pSubTask->MakeAbortable(...)) pNewSubTask = CreateSubTask(newTaskType, pPed); return pNewSubTask;`. cl folds the test
on the paths where `newTaskType` is a known constant, every path reaches the one return without its own read, and it
matched with no goto, the full build still ending in `matches`.
