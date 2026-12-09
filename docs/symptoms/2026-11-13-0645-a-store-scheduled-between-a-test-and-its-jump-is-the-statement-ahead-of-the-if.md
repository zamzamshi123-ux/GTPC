# A store scheduled between a test and its jump is the statement ahead of the if, and it moves registers far away

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: order

**Symptom:** a draft has `this` and a counter in each other's registers through a whole function and stack slots that
follow from it, and no declaration order or scope changes that. `InteriorGroup_c::SetupPaths` (595590): `this` in ebx
and `node - 1` in ebp for the original's esi and ebx, 2682 bytes. In the original a plain store of a register to a
local sits between a flag's `test` and its jump (`mov al, [esp+17h] / test al, al / mov [esp+4Ch], edi / jne`), where
the draft has that store after the `if`'s block.

**Try:** move the assignment ahead of the `if`. The scheduler can only put a statement's store between a `test` and
its `jcc` when the statement comes before the test's block ends, so `leftNode = node; if (!setupDoorNode) { ... }`,
not Android's `if (!setupDoorNode) { ... } leftNode = node;`. With the three side doors' assignments moved, the
registers were the original's everywhere (2682 bytes to 1518); the main door's `mainNode = node;` moved the same way,
ahead of the unconditional door stores, where nothing in the instruction order shows it, gave mainNode its slot and
took its register away, as the original reloads it at each use (1518 to 30). So when one of several twin blocks shows
a statement earlier than Android's, move it in every twin, the one that shows nothing included. The same function's
`cmp al, 0FFh / je` against the draft's `jle` was `!= -1` for Android's `> -1`, in three of four twin blocks only.
