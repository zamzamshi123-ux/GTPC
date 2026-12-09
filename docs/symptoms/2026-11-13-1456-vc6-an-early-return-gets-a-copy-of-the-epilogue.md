# VC6: an early return gets a copy of the epilogue

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: flow

**Symptom:** RenderWare (VC6): the original's early-exit test jumps to the shared `mov eax, reg; pop ...; ret` at the
end, where yours gives that path an epilogue of its own (`xor eax, eax; pop ...; ret`), or the other way round; or one
arm of an if/else ends in an epilogue copy in the original and another arm does in yours.

**Try:** read VC6's `blocks` lines (`logging-cl.py`, [VC6's block layout](../decompiling.md#vc6s-block-layout)). A
`copy L<n> for jmp@<line> cost=<c> limit=20 ... -> copied` line means a `jmp` to the shared return was replaced by a
copy of it (cost 20 or less at `/O2`; a call doesn't stop it, as it does cl 13). Only a `jmp` gets a copy: a jcc
straight to the return doesn't. So where the original's test branches to the shared epilogue, write the rest of the
body under the test instead of returning early: `_NodeCreate` (806de0) with `if (result) { ... } return result;`
loses Android's `if (!result) return FALSE;` copy and branches to the shared return as the original does. Which arm
gets the copy follows which arm ends in the `jmp`: in `_rwD3D9Im2DRenderOpen` (7fb480) the success arm's `jmp@112` is
copied, where the original's success arm falls into the return and the inlined close arm, laid out after it, has the
copy. A `pull L<n> after jmp@<line>` line is the same pass laying out a block that nothing falls into right after a
jump: `RwD3D9SetLight`'s FAKEMATCH (#1915) keeps the compare's false path falling into the copy so that the copy's block
isn't pulled after the growing loop.
