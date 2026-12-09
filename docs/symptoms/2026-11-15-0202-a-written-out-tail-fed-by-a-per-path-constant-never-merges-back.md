# A written-out tail fed by a per-path constant never merges back

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** the original reaches one shared tail from several arms that each load a different value into the same
register first (`mov edi, 38Bh; jmp tail`, `mov edi, 1F4h; jmp tail`, ...), and the tail uses that register
(`push edi; call [eax+2Ch]`). Writing the tail out in each arm (the #2551 lever, so that the copies' references
change the register priorities before cl merges them) does move the priorities, but the final code is far off.

**Try:** check what feeds the tail before writing it out. cl propagates the arm's value into its own copy (`push 0CBh`
where the shared tail has `push edi`), so the copies are no longer identical and cross-jumping can't merge them; a
`mov reg, X; jmp` into one tail in the original means the source had ONE tail with a variable there. In
`CTaskComplexFollowPedFootsteps::ControlSubTask` (695090) the `MakeAbortable(...); CreateSubTask(newTaskType, pPed)`
tail written into the FINISHED arm gave the constant 1 the prio it was missing (-107 -> -98, ebx) and into the three
inner arms -85, but 46 and 55 masked instructions against 23. A written-out copy can also move where a constant's
range STARTS: with the FINISHED arm's own copy, the 1's uses no longer meet at the entry block, and its `mov ebx, 1`
moved below the first tests (where the peephole then used it for a `test bl, ch` the original writes `test ah, 1`).
The lever is for tails whose copies stay identical: the same statements on the same variables in every path.
