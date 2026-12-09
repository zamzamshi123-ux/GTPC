# Identical case bodies get rotating scratch registers, so count the cases

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: flow

**Symptom:** several cases of a `switch` build the same value (here a `CRect` copied field by field through integer
registers), and the original has one block for some of them and separate blocks for others that differ only in which
of `eax`, `ecx`, `edx` carries each copy; one of the "identical" blocks shares its end with a case that has other
constants (`push 256.0; jmp` into the middle of that case's block). Ours merges a case into another one whole, has one
block fewer, and every scratch register after the `switch` is turned round by one (`mov ecx, [c17048]` for `mov edx`).
Reordering the case groups never gives the original's blocks.

**Try:** the copies' registers aren't the allocator's (no `node` line has them): cl hands them out in turn as it writes
the code, and the turn carries over from one block to the next in source order, so the same statement compiled five
times comes out in up to three forms, and cross-jumping then merges only the blocks whose forms agree. Work out the form
of each block in the original and find the order of *separate* case bodies that gives that sequence, counting a block
for every case label that might have had its own copy of the statement. In `CMenuManager::DrawBackground` (57b750) each
block with `w - StretchX(a), 0, w, StretchY(b)` moves the turn back by one (width in `ecx`, then `eax`, then `edx`) and
the centred one forward by one; the original has `ecx` for backgrounds 2 and 7, `eax` for 3 and 8, `edx` for 4 and 6,
and `edx` loaded next after the `switch`, which no order of five groups can give (4 such blocks and the centred one
bring the turn back to where it started, and 3 and 8 would both have to follow a block ending on `edx`). Seven bodies in
the enum's order, 2 3 4 5 6 7 8, each with its own statement, give exactly that: `ecx eax edx (5) edx ecx eax`, then 7
merges into 2, 6 into 4, and 3's end into 8's, which the centred one's end joins too. The function matched with that and
nothing else in the `switch` changed. A chain like this is quick to enumerate by hand or with a few lines of script once
two or three orders have been compiled to read each form's effect on the turn.
