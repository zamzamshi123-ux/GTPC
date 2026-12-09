# Cross-jumping always merges a copy that starts after a jump, and a fallen-into one only above a cost of 20

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a draft differs by one short copy of a tail (`mov al, 3; jmp`): the original keeps it as a block of its
own and cl sends its jump-table entry into another copy, or the reverse, and the block log's `merge tail n=1` lines
don't say why one one-instruction copy merges while two others like it, a few lines away, never do.
`CTaskSimpleGangDriveBy::LookForTarget` (627600, a draft): three `mov al, 3; jmp` and three `mov al, 1; jmp` to the
switch's end, of which only the two whole case blocks (`DRIVEBY_FIXED_LHS`, `DRIVEBY_FIXED_RHS`) merge.

**Try:** the rule, read in cl 13's `C2.DLL` (`10779cff`, and its caller's loop at `107522a1`-`107523f7`). For each
label, every pair of unconditional jumps to it is compared (the list's first unfinished jump against each one after
it; a stamp per jump only stops a pair being compared twice), walking back from both while the instructions are the
same. With `n` instructions the same: if the instruction before the first copy is an unconditional jump (`1077a0e7`:
the copy is a block nothing falls into, a table jump before it counts too) that copy is deleted whatever `n` is; else
if the one before the second copy is, the pair is swapped (`swapped=1`) and that one goes; else the copies merge only
if their cost (1 or 2 an instruction, capped) plus what was already merged at those jumps is more than 20 at `/O2` (2
when optimising for size). So a one-instruction copy that's a whole block always merges if any other jump to its label
has that instruction before it, wherever that is, and one that's fallen into never does. For a copy the original
keeps and cl merges, look for what fell into it in the original, or for why the other copies didn't jump to the same
label when cross-jumping ran; changing the other copies only moves which one it merges into (seen: the left/right
arm's `3` set to 2 merges `FIXED_RHS` into the `== 3` arm, and with that removed into `START_FROM_RHS`'s). Not found
for 627600. `tools/logging-cl.py`'s `merge tail` and `retarget twin` lines show each step.
