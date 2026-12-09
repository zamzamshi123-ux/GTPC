# 2026-11-16: 8149e0 CalculatePerturbedUVs matched (FAKEMATCH #2951); 754e20 first checks

**Done:** matched `CalculatePerturbedUVs` (8149e0) against rpmatfx.lib's effectPipesD3D9.obj, which is byte-identical
to the exe. The frame log hook (ida/vc6frame2/kit/hk6.py) on our compile and the SDK's slot map (smap2.py) showed the
gap was scopes, not reference counts. In order: du/dv as one RwV2d (the SDK's 8-byte slot at 88); pos1, pos2,
texCoords1, texCoords2 and scale at function scope (321 -> 36 lines, every one of the 34 slots the SDK's); the
texture coordinates' search assigning data, type, stride (31); brackets in `(d.x * factor) + texCoords.u` (29) and in
`scale = (texCoords2.v - texCoords.v)` (16); normal declared in each triangle loop's body (13); and the non-indexed
block normalising its light vector through a `recip` of its own (0, tagged FAKEMATCH #2951; the macro takes the
reciprocal's variable as a parameter). The function is now `static`, as in the SDK object.

**754e20 first checks:** the SDK object (rpworld.lib's d3d9vertexdeclaration.obj) is byte-identical to the exe. With
registers and esp slots masked it is 86 instructions off. Besides asm26's two shapes (the strip arms' minVert reloads,
the x block's stored cp.y), the masked read shows two more: the normalise loop's dot product multiplies y*y before x*x,
and its scale multiplies x as `fld st(0); fmul [x]` (the reciprocal first) where y and z are `fld [y]; fmul st, st(1)`.
Rotor check: the SDK loads RwEngineInstance into eax then ecx; ours eax, eax. Not worked further.

**Learned:** see 2026-11-16-2227-vc6-shared-frame-slots-give-each-locals-scope-and-identity.md. A frame that no
reference change fits is worth reading as scopes first.
