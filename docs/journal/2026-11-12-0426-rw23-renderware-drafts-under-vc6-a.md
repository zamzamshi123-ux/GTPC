# 2026-11-12: RenderWare drafts under VC6, batch a (rw23)

Measured all 128 RenderWare drafts under VC6 by address (`try-func.py --flags /DNONMATCHING`) and took ones nobody had
worked since 2026-11-11.

**Done**
- `_rwD3D9ImageGetFromRaster` (7ff270, d3d9convrt.c) matches and is accepted: the unlock flags compared `== TRUE`, the
  image depths as an if chain with 32 first, and two error messages without the full stop the game's strings don't
  have.
- `D3D9AtomicAllInOneNode` (7575f0, nodeD3D9AtomicAllInOne.c) matches and is accepted, with the mesh header read again
  at the start of the instancing arm (FAKEMATCH #1926, new).
- `_rpD3D9GetVertexShader` (75eed0, d3d9vertexshader.c) from 293 bytes to 29: the search's result is the flag tested
  for the shared tail, with `index = 0` when the last shader is the one asked for.
- `_rxD3D9VertexShaderAtomicAllInOneNode` (7582f0) from 887 bytes to 821 with the same mesh header re-read.

**Learned**
- docs/symptoms/2026-11-12-0426-vc6-a-flag-compared-with-true-keeps-true-in-a-register.md
- docs/symptoms/2026-11-12-0426-a-draft-whose-code-matches-can-still-differ-in-its-strings.md
- docs/symptoms/2026-11-12-0426-vc6-a-search-result-tested-again-puts-the-shared-tail-after-the-found-arm.md
- docs/symptoms/2026-11-12-0426-vc6-a-field-the-original-loads-at-an-arms-start-is-read-into-a-local-there.md

**Left**
- `_rpD3D9GetVertexShader`: VC6 keeps the descriptor in edi and the search's low bound in esi, the original the other
  way round. Declaration and assignment orders in the search, the descriptor in a local of the caller or of the search,
  the search taking the descriptor pointer, and swapped comparison sides didn't move them.
- `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410): the x87 term order of the blends, as for the one-bone blends.
- `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0): unchanged. The original stores 0 to `temmatrix.flags` before the
  first loop and reads `hierarchy->pNodeInfo` into a register before `_rwD3D9VSGetInverseWorldMatrix`, then walks the
  node infos, the bone matrices and the constants with pointers; with both written in, the loop's pointers come out
  as the original's but the zero moves to ebx and the stores' order differs (525 bytes, from 504), so it's left as it was.
