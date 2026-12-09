# VC6 emits a static after its first caller: compare the object's function order with the binary's, not the source's

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** you want to use the binary's function order as evidence of the source order (#2285, symptom
2026-11-13-1511), but a file's `static` functions sit in the binary away from where any source order would put them.
VC6 compiles a non-static function where it's defined, and a static that nothing has referenced yet only after the
first function that references it. The statics that function references come right after it, in definition order and
depth first (each one followed by the statics only it references). `llvm-objdump -t` of our object shows the result.
In palquant.c, every helper is defined above `RwPalQuantResolvePalette`, and they come out after it as CountLeafs,
assignindex, addvolume, StatsAdd (addvolume's), FindBestCut, CalcNodeWeights, ExtractNodes. In bameshop.c
TriStripMeshGenerate is followed by SortPolygons, TriStripJoin, TriStripStripTris, then the strip's own statics
(TriStripBinEntryArrayCreate, then its TriStripAddEdge, then TriStripMarkTriUsed and TriStripFollow).

**Try:** compare the order of the object's `ty 20` symbols (helpers/rword/objord.py) with the functions' addresses.
Where the two agree, VC6 compiles the file's functions in the original's order, so moving definitions can't help through
#2285's lever. That held for 24 of the 35 RenderWare files with drafts, including the files of the ten drafts whose notes
(#2232, #2241, #2262, #2280) put the difference in the register allocator. Where they differ, predict the original's definition order from the rule. In palquant.c,
LeafAddPixel ahead of AllocateToLeaf, RepresentativeColor ahead of assignindex and CountLeafs after CalcNodeWeights put
the object exactly in the binary's order. Every function kept its bytes (the four drafts too). Only a caller compiled
after a callee it calls can be affected. An inlined static makes no difference: d3d9rendst.c's five setters as statics
above or below `_rwD3D9RWSetRenderState` gave the same code.
