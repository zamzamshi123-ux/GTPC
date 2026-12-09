# RenderWare under VC6, pass 4 (rw4)

A pass over bavector.c's last drafts (the #1938 lead) and the large RenderWare drafts no pass had reached:
d3d9vertexdeclaration.c, palquant.c, the skin plugin's D3D9 files, rpskin.c's RpSkinCreate and d3d9rendst.c.

Matched (8): `VectorMultPoint` and `VectorMultVector` (#1938's bracketed products, plus RwV3dAddMacro-style brackets on
VectorMultPoint's sums with pos; FAKEMATCH #1937), `RepresentativeColor` (RwRGBARealScale and store-then-test clamps),
`_rpD3D9VertexDeclarationInstV3d`, `InstV2d` and `InstV3dComp` (each loop walking a copy of mem, FAKEMATCH #563 as in
InstIndices; Comp also with RPV3DFROMVERTEXNORMAL), `UnInstV3d` and `UnInstV2d` (UDEC3 fields in function-level
locals).

Closer: `RwPalQuantMatchImage` 100 -> 34 instructions (GetOctAdr inlined as Android has it), `InstWeights` 300 -> 55,
`InstV3dMorph` 373 -> 90 (both with the mem copy).

What worked: rereading old cl 13 / 9044 notes as source shape, as #1857 says. Three of the five vertex-declaration
"temporaries in dead argument slots" drafts were just mem walked directly instead of through a copy. The UDEC3 case
needed function-level locals. Two SDK macros (RPV3DFROMVERTEXNORMAL, RwRGBARealScale) replaced written-out products.

Not solved: VectorMultPoints (VC6 moves the two pointer steps and the count's dec into the body; 10 instructions),
the d3d9rendst drafts (an inline budget, see the symptom file), the skin drafts (registers and slots throughout, notes at
the top of each comment), RpSkinCreate, assignindex, addvolume, ResolvePalette, InstTangent.

Helpers in `/home/owner/.cache/gtasa-pc/helpers/rw4/`: `vdecl.py` (mem-copy transform of a vertex-declaration
function), `coord.py` (per-site coordinate search over regex replacement forms), `runx.py` (applies a transform module
to one function and scores it), `sweep.sh` (normalised instruction counts for a list of drafts).
