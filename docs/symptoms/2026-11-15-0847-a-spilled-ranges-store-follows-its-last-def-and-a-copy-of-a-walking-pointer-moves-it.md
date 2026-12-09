# A spilled range's store follows its last def, and a copy of a walking pointer moves it

Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.

Family: locals

**Symptom:** the code is the original's register for register, but a store of a register to a stack slot (a spilled
value whose slot is read again later, typically in a loop) sits in another block: in the test's block before the `je` in
ours, inside the `if` in the original (or the other way round). The scheduler can't move a store across a branch, so the
block is decided earlier, when the colourer spills the range.

**Try:** the store goes right after a definition, never anywhere else (C2 `spill_store_after_defs` 1074e05d, the last
step of `colour_spill_dropped_ranges` 1074d99c; it is the only place that calls the store builder 10718f5f for a split
range). Precisely:
- For each spilled range, C2 works out where its stack slot is still wanted: a block wants it at its end when a block
  below reads the slot (a reload, or a point where the range has no register) before the range is defined again. Every
  definition ends the want, whether or not it gets a store.
- Each block is then walked bottom-up. The first definition met (the block's last one, in source order) whose slot is
  wanted below it gets the store, right after it; the definitions above it in the same block get none.
- So the store sits in the block of the definition, even when only one arm (say a loop inside an `if`) reads the slot.
  To get it into the `if`, the stored thing has to be *defined* in the `if`.

A local initialised from a value that's already in a register (`RwFrame *pParentFrame = m_aCarNodes[20];` inside
`if (m_aCarNodes[20])`) doesn't count as a definition there: copy propagation turns it into the test's value, so the
range starts in the test's block and is stored there. A copy of a local that's assigned again later, such as a pointer
that then walks a list, survives as its own range, starting at the copy. `CTrailer::SetupSuspensionLines` (6cf1a0)
matched with `RwFrame *pFrame = m_aCarNodes[20]; RwFrame *pParentFrame = pFrame;`, with `pFrame` then walking the
parents and the loop comparing it with `pParentFrame` (libGTASA's DWARF puts the two declarations on lines 191 and 192).
The same copy of a local that's set again only once, by a call's result in straight-line code, was still folded, so
check the form with try-func.

Checked on tiny cases with a hook on 1074e05d in a logging C2: a def in the test's block with the reload in the `if`'s
loop is stored in the test's block; a def ahead of a loop is stored at the def; with two defs, one ahead of an `if` and
one in it, both are stored; with two defs in one block, only the second is; a walking pointer's copy in the `if` is
stored in the `if`, while the same function with the copy taken from the member stores in the test's block. The kit is
in the compiler-analysis notes (`ida/spillst`).
