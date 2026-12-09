# 2026-11-18: #2826's vertex pointer: variants tried, notes only

**Done:** tried 13 forms for the per-vertex pointer reassignment in `CSprite::Set4Vertices2D` (70e1c0, 70e2d0) and
`sub_710d50` (710d50). Recorded them in
[symptoms/11-18-2151](../symptoms/2026-11-18-2151-an-index-variable-stepped-per-vertex-gives-the-same-edges-as-a-pointer-set-again.md).
The code is unchanged.

**Learned:** an index local stepped per vertex (`&maVertices[n]`, `n++`) gives the same scheduler edges as setting the
pointer again. It matches both `Set4Vertices2D` and either block of 710d50 on its own. With both 710d50 blocks in index
form, three loop-exit reloads swap (6 bytes). None of Android's `pv++` forms (parameter stepping, `++pv` in the macro,
an inline setter) avoids the `add eax, 1Ch`. An unrolled loop doesn't give 710d50's edges either.

**Decided:** keep the tags. The index form is no better backed than the reassignment: Android and the DWARF have one
`pv` with `pv++`, and no index.

**Next:** a backed form would have to come from the original's headers (a macro or inline that steps the pointer) or
from another unit's matched vertex code written this way.
