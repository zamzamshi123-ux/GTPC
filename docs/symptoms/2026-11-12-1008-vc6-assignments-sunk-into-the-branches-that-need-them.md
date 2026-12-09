# VC6: an assignment sunk into the branches that use it, and arms turned round

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: order

**Symptom:** a RenderWare draft where the original jumps from several arms straight into one shared block (a flag VC6
"threads" away), or shares an epilogue between different returns than the draft does, and where registers and slots
further down are rotated. Bracket, operand-order and declaration-order searches change nothing.

**Try:** move statements between blocks, not within them, one compile per variant when the function inlines a static
helper (`build/rw6b/inpl.py`, `swp.py`, `prod.py` in the rw6b worktree, copied to
`/home/owner/.cache/gtasa-pc/helpers/rw6b/`). Fixes that matched:

- `RpHAnimHierarchyUpdateMatrices` (7c51d0, 65 instructions off): the hierarchy's root frame assigned only in the arms
  that set `needHierarchyLTM` (the original loads it only after both flag tests pass), with
  `hierarchyRootFrame = ...; parentMatrix = &hierarchyLTM; needHierarchyLTM = TRUE;` in that order in the last arm,
  and the node loop's steps at the end of its body as frame, matrix, node info. VC6 then threads the flag away and
  each arm jumps into the one copy of the LTM code, as the original.
- `RwD3D9DestroyVertexBuffer` (7f56a0, 4 instructions): the joins under `if (freelist != NULL)` with the new free part
  in the `else`, instead of `if (freelist == NULL) { ...; return; }` then the joins: the new part and the end of the
  joins share one epilogue and the not-found return keeps its own.
- `RtAnimInterpolatorAddAnimTime` (7cd8d0, also SubAnimTime in #1960): `RwBool triggered = FALSE;` then
  `triggered |= (A) && (B);` (looped cleared first) makes VC6 work the test out in eax and copy it to the variable's
  register, where a direct assignment targets the register (or brings in a zero register).

Not fixed this way: the x87 interleaving of integer stores (VC6 places them from the end of the block, not by their
source position, RwMatrixRotateOneMinusCosineSine) and register pairings of inlined loop counters (DXT3).
