# VC6: floats in frame slots of their own, where ours take a dead argument's slot, are the members of a vector

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 has every instruction of the original but its frame is 8 bytes short
(`sub esp, 34h` against `3Ch`), so most stack offsets differ. Ours keeps one float local in the slot of an argument
that is dead by then (`fst [esp+50h]`, above the return address) and another in a 4-byte slot below the vectors; the
original has them next to each other inside the frame (`[esp+34h]` and `[esp+38h]`), with 4 more bytes after them
that no instruction touches. A third float of the same kind never leaves the x87 stack on either side.
`MatrixOrthoNormalize` (7f1930, bamatrix.c): `RwReal rightRecip, upRecip, atRecip;`, as Android's text has them.
Hoisting, inlining or re-scoping the floats doesn't move it, by the earlier passes' notes.

**Try:** make them the members of an `RwV3d` (`vOuter.x = _rwInvSqrt(length2); RwV3dScale(&right, &right, vOuter.x);`
... `if (vOuter.x > 0)`). A 12-byte variable can't go in an argument's 4-byte slot, it keeps all 12 bytes when one
member is never stored, and its members sit in declaration order: that is the pair of neighbouring slots with a dead
one after. Here Android's text declares `RwV3d vInner, vOuter;` and never uses them, which is where the names come
from; the three dot products further down share the same 12 bytes in the original and are the other vector. The
two vectors the other way round, or one vector for both, give the same bytes, so only the fact that they are vectors
is shown. Floats of their own for the dot products with a vector for the reciprocals give a frame of 0x40.
