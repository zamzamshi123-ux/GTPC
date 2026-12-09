# VC6: a call's argument read into a named local turns the scratch registers back by one

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, every scratch register in a loop body (and in the loops after it) is one turn ahead of the
original's (ecx, edx, eax where the original has eax, ecx, edx), starting at the first argument pushed in the body,
while the callee-saved registers and the instructions are the same.

**Try:** the argument read into a named local first. In `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0),
`RwFrameGetLTM(nodeInfo[i].pFrame)` passed straight to RwMatrixMultiply had the turn one ahead in all three loops;
with `RwFrame *node = nodeInfo[i].pFrame; RwMatrix *ltm = RwFrameGetLTM(node);` (the locals libGTASA's sibling
_rpSkinPrepareAtomicMatrix has in the same loop, x86matbl.cpp's DWARF) all three loops' scratch registers are the
original's: 76 lines off to 5. `node` alone does the same, `ltm` alone doesn't (76). Before the bone rows were written
through an inlined helper's own pointer the same two locals were worse (110), so retry a local the DWARF shows after
other changes (solo98, 2026-11-15).
