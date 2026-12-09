# Frame ties follow the order-regs block order, and a later address-taken block frees a call result's slot

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a draft's frame has the original's slots but in another order among variables of one size and one
reference count (`frame-model.py show`), or a call result's temporary (`$T`, a struct returned through a hidden
pointer) has a slot of its own where the original shares one, in a function with exception handling.

**Try:** for the order, find where each tied variable reaches its count. Read from cl 13's C2.DLL (`1075bdb7` walks,
`1075cca1` inserts): the walk goes over the function's block list, which is the instruction order of the `blocks ...
order regs` line (checked with a hook marking each block in the `frame refs` line), and in each real instruction the
source operands, then the destination's; a memory operand or an address of a variable still in memory counts 1, and a
call carrying an exception-handling alias counts 1 for each variable in it. A new variable goes after all of its size;
each further reference moves it ahead of those of its size with strictly fewer. So among one size and one count, the
first is the one whose last reference comes first in that order, not in the source's. Small cases with `volatile`
locals (`a b a b`, `a b b a`, and an if/else whose arms read one each, written both ways round) give exactly that. A
source change can only reorder a tie by moving a last reference into another block of that order or changing a count;
in `CWaterLevel::RenderBoatWakes` (6ed9a0) the original needs the call's block after the outer loop's latch, and no
form tried did that. For the call result: with exception handling, the last block in source order that declares an
address-taken local gives every call outside an EH state its alias
([exception handling's aliases](../decompiling.md#exception-handlings-aliases)); a `$T` from a call in that block is
in it and is live from the first call to the last. A block of its own after the call, holding a local built by an
inline constructor (no code), becomes the last group instead and frees the `$T`. `CAutomobile::ProcessBuoyancy`
(6a8c00) matches with `{ CVector vecSplash(0.0f, 0.0f, 0.0f); }` after GetSpeed in the dry wheel loop, where Android's
line table has 68 lines with no rows (FAKEMATCH #2552, as #2403). Declaring the local in GetSpeed's own block doesn't
do it: that block's group still has the `$T`.
