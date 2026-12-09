# 2026-11-17: rpD3D9VertexDeclarationInstTangent's first colouring pass (r754b)

**Done:** notes only. `rpD3D9VertexDeclarationInstTangent` (754e20) is still a draft at 80 lines off its SDK object
with registers and stack slots masked (the SDK object is byte-identical to the exe).

**Learned:**
- The first pass, read with vc6spill's sphook (the per-block sums reproduce every logged prio): a 1112, b 1040, c 992,
  a*12 680 (edx), b*12 and c*12 608 (edi, ecx), tangents 466 (ebp). It ends at tangents' pick, when the &texCoord[a].v
  temporary (prio 216) loses its last register and is rematerialised; everything else is split then.
- The SDK object folds that temporary's first use into `[ebx+8*eax+4]`, so its rematerialisation came after
  texCoord's piece took ebx: not in the first pass (symptom 2026-11-17-0149).
- Taking tangents out of the triangle body (probe) still gives c*12 ecx, since b doesn't overlap it. Keeping b live
  past c*12's definition (probe) ends the first pass earlier, but the split puts 15 cost-free references in the z
  block, tangents' prio there is 1076, and it takes ebp first again.
- No change from: (1/cp.x)*cp.y in the x block, `x = x - tangent` or a pointer to .z in the updates, RwInt32 a/b/c,
  minVert + indices[n], the degenerate test bracketed or as three ifs, a block-scope copy of tangents, probe reads of
  tangents/pos/texCoord in the edge block. A named minVert local gives 73 masked but loads minVert ahead of the loop,
  which the SDK object doesn't.

**Next:** the requirement is two-sided: the first pass must end before c*12's turn, and the split must leave tangents
below the edge block's texCoord/pos pieces and c*12. Kit: ~/.cache/gtasa-pc/helpers/r754b/.
