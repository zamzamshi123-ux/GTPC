# A field the original loads at an arm's start, for a call at its end, is read into a local there

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: registers

**Symptom:** a VC6 draft is the original's code with esi and edi swapped all through, and one spot where the original
loads a field into a scratch register at the start of an arm (`mov eax, [edi+18h]` / `mov edx, [edi+54h]` /
`cmp eax, 1`) and keeps it for a call's argument at the end, where VC6 compares the first field in memory and loads the
second at the push. `D3D9AtomicAllInOneNode` (7575f0, nodeD3D9AtomicAllInOne.c): `geometry->mesh` passed to
`_rxD3D9Instance`, 494 bytes off. Passing the function's `meshHeader` local (set at the top) instead gives the original's
esi/edi, but keeps `meshHeader` in ebp all function long (537 bytes).

**Try:** set the local again at the arm's start, `meshHeader = geometry->mesh;`, and pass it. It matched (FAKEMATCH
#1926, as nothing shows the original had that statement). The same in `_rxD3D9VertexShaderAtomicAllInOneNode` (7582f0)
took it from 887 to 821 bytes.

**Later (#1926, 2026-11-12):** the statement is the original's, so it's untagged. The arm is reached after
`RwResourcesFreeResEntry`, and the original loads `[edi+54h]` there; in `_rxD3D9VertexShaderAtomicAllInOneNode` it
does so while ebx still holds the header from the top. A compiler doesn't turn a reuse of a local into a load of the
field it came from across a call that may change the field, so the source reads `geometry->mesh` in that arm.
Android's OpenGL node (`_rxOpenGLDefaultAtomicAllInOneNode`) passes its `meshHeader` local unchanged.
