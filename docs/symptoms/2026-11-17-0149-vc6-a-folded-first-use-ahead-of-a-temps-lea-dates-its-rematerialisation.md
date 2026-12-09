# VC6: a folded first use ahead of a temporary's lea dates its rematerialisation

Family: locals

**Symptom:** under VC6 (RenderWare) a common-subexpression address is used twice, and the SDK object folds the FIRST
use into an addressing mode (`fsub [ebx+8*eax+4]`) and only then builds the temporary (`lea ecx, [ebx+8*eax+4]`, stored
to its slot, reloaded for the second use), where ours builds the temporary first and reloads it for both uses
(`lea ebx, [...]; mov [esp+20h], ebx; ... mov ecx, [esp+20h]; fsub [ecx]`). Seen in
`_rpD3D9VertexDeclarationInstTangent` (754e20), &texCoord[a].v.

**Why:** in the colour log (sphook's `remat` line, vc6col_TrySourceSplit) the temporary is rematerialised when it
loses its last free register, and that ENDS the colouring pass: the first pass stops right there and every range still
uncoloured is split and re-prioritised. A use can only be folded back into its source if the source's base (texCoord
here) is in a register at that point. So the SDK's folded first use means its base's piece was already coloured when
the temporary was rematerialised, i.e. in a later pass than ours (in 754e20 ours is rematerialised in the first pass,
at tangents' pick, before texCoord has any register).

**Try:** read the order of the first pass in the logging C2 with sphook installed (`node`/`pick`, then the `remat` line
that ends it). If the SDK object folds the first use, look for a change that makes the first pass end earlier, or keeps
the temporary a free register through it; then check which ranges the next pass colours ahead of the ones you need.
