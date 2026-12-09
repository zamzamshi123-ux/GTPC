# A register priority is block weight times the ranges in the block times the cost of the references

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a colour log `prio` that a reference more or less doesn't move as expected, or that moves when a statement
is added to a block the range doesn't appear in. C2's priority pass (`10725e1e`, colour_compute_priorities) adds up, block
by block, `w * n * c` for each range referenced in the block and takes `w * n` off each range live through the block
without a reference. `w` is the block's weight, 1 shifted left by its loop depth (1 outside loops, 2 in a loop, 4 nested);
`n` is the number of ranges of the class referenced in that block; `c` is the cost of the range's references there: 2
for each definition or use of a variable or temporary, and for a constant's temporary 0 for a use whose other operand
isn't in memory (a push, a register compare) and 1 for one that is (`cmp [eax], 1`, `test [esi+1Eh], 1`). The `weight` in
the log is the same sum without `n`, less `w` for the constant's own load. Recomputing every range's priority from these
per-block numbers gave the logged value for all 527 ranges of TaskSeekEntity.cpp (helpers/idareg/chk.py, with the extra
hooks of helpers/idareg/hk.py).

**Try:** a range one point short at a tie can be moved by one range more or less in one block: on 6513a0 the group pointer
tv1778 lives in a single block with `n=5` and `c=6` (30), and pAnim gets `5*8` from that block; one more range referenced
there (a probe `gIdaProbe++;` after the fourth `ComputeCriticalBlendTime`) made it 36 against pAnim's 38, so pAnim went
first and took ebp, as the original has it. A natural statement that adds a range in that block, or takes one off a block
pAnim lives through without a reference, is what the draft needs.
