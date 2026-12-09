# A destructor call per return counts in the frame's sort, though cross-jumping merges them

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a sorted frame (over 128 bytes) has two class-type locals' slots the other way round, with the same code.
`CWorld::TestSphereAgainstSectorList` (566140): OurMat and OurColData swapped, so every reference to either is a
disp32 where the original has a disp8. The `frame` lines give OurMat 7 references in 72 bytes against OurColData's 4
in 48: three of OurMat's are `~CMatrix` calls, one per return, of which cross-jumping later leaves two, but the frame
is packed before that and counts all three.

**Try:** write the returns that do the same thing as one. Two `if (...) { ...; return pEntity; }` blocks written as one
`if (NumCols || (...))` leave OurMat 6 references (a tie the sort settles the original's way), and the function
matched. Any local with a destructor counts one reference per return path that runs it, so the number of `return`
statements in the source is a lever on a sorted frame even when the listing ends up with the same epilogues.
