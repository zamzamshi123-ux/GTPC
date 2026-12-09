# 2026-11-15: three held-back RenderWare leads, notes only (rwheld)

**Done:** worked the three leads worklist-10 had held back for their six-hour cooldown, each against its SDK object
under logging VC6 (variants run one at a time). None matches; each draft's comment has the findings.

- 749f70 RpClumpClone (2): AA3's declaration-count lever (8001e0's window of 4 in every 64) doesn't reach the join's
  two reloads. Five sweeps of 1 to 67 declarations: after the function's locals, ahead of them, in the inlined
  callback, in RpClumpForAllAtomics, and file-scope statics ahead of the callback. All 335 give the same 2. Like
  7ffff0's swap, this one doesn't move with the count.
- 816a80 _rpMatFXD3D9VertexShaderAtomicDualRender (6): AA1's named call arguments (the matrix, the dispatch, both,
  either order), an aggregate local, libGTASA's raster locals and a dozen spellings of uvAnim and its test leave the
  same 6. All three loads are one turn of the eax, ecx, edx rotation, and the first one that differs is the matrix
  load: ours reuses eax (matFXData's register, free at its last use) where the original takes ecx. So in the original,
  either eax was still busy there or one more turn was taken between the dispatch's load and the matrix's.
- Skin blends 7c9da0, 7ca240, 7ca330, 7ca410: AA1's sibling locals (`_rpSkinGenericMatrixBlend`'s copies and loop
  locals). Copying the matrix parameter into a local renumbers its symbol and turns products round. Blend1Matrix's
  best of 126 forms is 28 (from 42): `m = matrix` at the top plus a loop-local normal output pointer. Copies of the
  input pointers make it worse. In Blend1Weight, the 20 forms that keep the size stay at 45.

**Next:** 816a80: find what in VC6's code generator takes a turn without leaving an instruction behind (a peephole
dropping a reload the register already holds is the candidate). Blend1Matrix: from the `m` local, try the
ida/vc6cs probe for the remaining products.

Tools: build/rh/ in .wt/rwheld (tv.py/vc.sh from helpers/rwz2 pointed at this worktree; tvm.py diffs several symbols
from one compile; vr.py runs a list of substitution variants serially; sweep.py/sweep2.py insert N declarations after
or before an anchor).
