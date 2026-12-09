# 2026-11-13: rw4, skind3d9.c: the all-in-one node matches; the vertex shader render from 350 instructions off to 59

Task: the drafts rw3's triage puts down to order. Claimed on #341.

**Done**
- `_rwSkinD3D9AtomicAllInOneNode` (7c7b90, 1232 bytes) matches and is accepted. No FAKEMATCH. Four things, each in the
  original's code: the private data read ahead of the atomic; the mesh header read from the geometry again ahead of
  the instancing call (as `D3D9AtomicAllInOneNode` has it); the dynamic buffer's offset in a local, divided by the
  stride once ahead of the meshes' loop; and the CPU path's resource entry in a local with the header's offset added
  once behind the two arms, which was the whole ebx/ebp swap
  (docs/symptoms/2026-11-13-1219-vc6-an-offset-added-once-*).
- `_rpD3D9SkinVertexShaderAtomicRender` (7c8060) stays a draft: 350 instructions of 468 off to 59 of 452, with the
  original's frame and blocks. What was read off the code is in its comment; the two symptom files
  -vc6-a-value-worked-out-once-* and -vc6-a-load-ahead-of-a-tests-jump-* have the mechanisms.

**Learned**
- With registers masked, a draft's remaining difference shows as flow or content only; 7c7b90 was down to nothing
  masked and 78 unmasked, one swap. The allocator's log then says which two ranges to turn round and by how much
  (142 against 138 here), and the fix was a form the code already hinted at.
- The block order reading works one level down too: which arm is the `else` (the packed upload is the last block, so
  the test is `<=` with it in the else), and `ja` against `jg` or `jbe` against `je` for the operands' types.

**Left**
- 7c8060: the constants' sum (`lea ecx, [ecx+ecx*2]; add eax, ecx` in the original, a reassociated
  `lea edx, [eax+ecx*2]; add ecx, edx` here) and the order of three loads at the run lengths' start. Tried: the sum in
  the test or in a local, either operand order, `3 *`, the comparison turned round, a signed local, a local for the
  bones' constants; five orders of the run lengths' statements, post-increments, a `for`.

**Next**
- nodeD3D9AtomicAllInOne.c's vertex shader node (7582f0), which has the same shape as 7c8060.
