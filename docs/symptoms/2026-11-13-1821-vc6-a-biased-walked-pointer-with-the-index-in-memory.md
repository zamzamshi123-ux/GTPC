# VC6: a destination walked with a bias (`lea esi, [eax+28h]`, stores at negative offsets) while i stays in memory

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a RenderWare loop that writes a block per iteration (three `RwV4d` rows of a bone matrix) through one
induction register set up as the base plus a constant (`lea esi, [eax + 28h]`, stores `[esi-28h]..[esi+4]`), with the
loop index kept in a stack slot and incremented there, where the draft's `shaderConstantPtr += 3;` walks the pointer
itself (`mov esi, [esp+N]`, stores from `[esi]`).

**Try:** index the destination by the loop variable instead of stepping it: `MACRO(&shaderConstantPtr[i * 3], ...)`.
VC6 strength-reduces that to a biased pointer and keeps i. In `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0) this, with
the arm's locals read off the asm (a matrix array read in the else ahead of the inner test, `temmatrix.flags = 0;`),
took the draft from 218 sequence-diff instructions to 78. The bias VC6 picks follows the order of the twelve stores in
the macro: it is the offset of the second or third store written (+8 in row order, +20h column by column, +28h with the
rows reversed, +24h or +14h with one row moved), but every order tried that gives +28h also changes the order the stores
are issued in, which the original has strictly ascending, so the original's statement order is still open.
