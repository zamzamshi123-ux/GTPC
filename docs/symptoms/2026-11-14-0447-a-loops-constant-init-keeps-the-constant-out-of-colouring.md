# A loop index's constant initialiser can keep that constant out of the register allocator

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** the original keeps a small constant in a callee-saved register for the whole function (`mov ebx, 1` at
the top, then `push ebx` for `true`, `test [esi + 1Eh], bl`, `cmp [eax], ebx`) and a loop index that starts at that
value shares the register (`inc ebx` in the loop, no `mov` before it), while ours writes every use as an immediate,
gives the register to the loop index (`mov ebx, 1` before the loop) and to a local the original keeps in its slot. The
logging compiler's colour section has no node for the constant at all, though its `constant ... key=1` line has refs.
Seen in `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090, TaskSeekEntity.cpp).

**Try:** probe with the logging compiler which use keeps the constant out: there, taking away either the loop's
`i = 1` (as `i = 2`) or the 1 passed on the paths that join at the end (MakeAbortable's priority) brought the constant
in as a `tv0` node with weight=1, which took ebx and gave the original's code everywhere but the loop's init; taking
away other uses (the `true` pushes, a `> 1` compare) changed nothing. The natural source that keeps both uses and still
gets the register isn't found yet.
