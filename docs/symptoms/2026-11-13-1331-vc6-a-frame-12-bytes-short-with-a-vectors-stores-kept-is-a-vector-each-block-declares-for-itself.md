# VC6: a frame 12 bytes short, with a vector's stores kept where the original has none, is a vector each block declares for itself

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 has a frame of 0x1e4 against the original's 0x1f0, and in one of three
per-vertex blocks it stores a vector's three members after scaling it (`fstp [esp+10h]` ...) and reads them back from
memory, where the original leaves the scaled members on the x87 stack and never stores them (`fld st(1); fmul [normal.z]`
straight after the three multiplies). The same vector at the top of the function is passed by address to a function in
another block. `CalculatePerturbedUVs` (8149e0): `RwV3d pos, normal, tangent;` at function level, with
`_rpD3D9VertexDeclarationUnInstV3d(tangentType, &tangent, ...)` in the block that reads tangents and the tangent
worked out from the triangle in the other two.

**Try:** declare the vector in each block that uses it (here in the macro the two triangle blocks share, and in the
tangent block's loop). The function-level vector kept every store in the block that never passes its address; with a
vector of its own there, VC6 stores it only where it is read back from memory (ahead of the call between) and keeps
the scaled members on the stack. The offsets say which variables are per block: the original has `normal` at 0x14 in
the tangent block and at 0x20 in the triangles', where the tangent block has its `tangent` and the triangles' block
has `lightVector` at 0x14, while `pos` and `texCoords` are at one offset everywhere. So blocks that can't both be
live share stack bytes, and the frame is as big as the biggest block needs: 0x1e4 with one `normal` and `tangent` for
the function, 0x1f0 with each block's own. With the triangles' own `tangent` alone the draft went from 222
instructions off to 94 with registers masked, and its slots lined up (1021 to 591 unmasked).
