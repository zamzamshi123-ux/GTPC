# VC6: a second read the original doesn't merge with the first goes through a pointer set in another block

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: order

**Symptom:** a RenderWare draft under VC6 tests `processed[indices[i]]` at the top of a loop and assigns
`index0 = indices[i]` in each arm of an `if` below it. VC6 makes one load of the two (the zero-extended index kept from
the test, spilled to a stack slot of its own, so the frame is 4 bytes bigger, and `i`'s register reused in the arms:
`inc ecx`, `add ecx, 2`). The original loads `indices[i]` again in each arm (`xor esi, esi; mov si, [ebx+ecx*2]`),
keeps `i` in ecx throughout (`lea eax, [ecx+2]; lea edx, [ecx+1]`) and has no slot. `CalculatePerturbedUVs` (8149e0).
None of these stops VC6 merging the reads: `*(indices + i)`, a cast on the subscript or the pointer, the test wrapped
round the body instead of a `continue`, a `switch` for the `if` chain, a copy of the pointer or of `i` in a local,
index0 assigned ahead of the test, another type for the index variables, the store to `processed` moved up, or 400
other common subexpressions ahead of the loop.

**Try:** read the second one through a pointer to the element that is set in another block than the read:
`index = &indices[i];` after the test (or ahead of it), then `index0 = *index;` in each arm. VC6 looks for common
subexpressions before it puts the pointer's value back into its uses, so the arms' read is a different tree from the
test's and is loaded again; the code is otherwise the same, as the pointer itself needs no register. A pointer set and
read in the same block as the test is put back first and merges (`index = &indices[i]; if (processed[*index])` does,
with the arms reading `indices[i]`), and so do both reads through the pointer. Different variables holding the same
pointer do the same (`lockd[i]` against `indices[i]`), but then each has its own load.
