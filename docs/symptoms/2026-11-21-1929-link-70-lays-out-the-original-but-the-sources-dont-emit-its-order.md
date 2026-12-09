# LINK 7.0 lays out the original, but the sources don't emit its order

Family: tools

**Symptom:** `tools/link7.py` links the matching build's objects (cl's and ML's, unchanged) with deps/vc7's LINK 7.0
in the original's object order, and it links, with the original's section names and order, the EH tables, funclets,
initialisers, `.CRT$X*` and `.bss` grouped where the original has them, and `/OPT:NOREF`, `/FIXED`, no `/ORDER`, as the
original's layout says it was linked. But it drifts from 404360 on: 191 of 470 cl objects emit their own functions in
another order than the original's (1,660 of 11,819 out of place), 1,379 of 16,174 .text COMDATs would come from another
object than the one the original has them among (404330's `CMaths::Min`, which our IplStore.cpp doesn't emit), 66
references only config/aliases/ joins (10 of them into the middle of another object's data), and RenderWare, libpng
and zlib were libraries in the original (their code is interleaved with D3DX's in pull order). `/ORDER` can't stand in:
it moves what it names to the front and refuses static functions (483 of 16,823, LNK4037).

**Try:** `link7.py --emulate-order --compare` reorders each object's section table as the original's (and gives an
inline copy the original's place in the first object that has it), which stands in for sources in the original's
order: 829 of 879 objects' code then comes out laid out as the original's, against 632 without. What's left is source
work, listed in docs/decompiling.md#linking-with-link-70: define each file's functions in the original's order, make
each file instantiate the inline copies the original's did, define the 10 names where they are, and make RenderWare a
library again. Until then the build stays on ld.
