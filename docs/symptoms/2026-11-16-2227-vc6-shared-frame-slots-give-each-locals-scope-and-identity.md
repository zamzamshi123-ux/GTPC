# VC6: the SDK object's shared frame slots give each local's scope, and whether twins are one variable

Family: locals

**Symptom:** a big RenderWare draft has the SDK object's instructions (registers and esp slots masked: almost no
difference) but hundreds of lines off on stack offsets, and no reference-count change reproduces the SDK's slots.
CalculatePerturbedUVs (8149e0, effectPipesD3D9.c) was 321 lines off with 33 masked.

**Try:** log both frames with ida/vc6frame2's hook (hk6.py, vf.py) and name the SDK's slots through the alignment
(smap2.py). Then read the sharing as scopes, not counts. VC6 keeps an address-taken local live through its whole
scope (#2883), and packs each local into the newest slot that holds nothing it conflicts with:
- twin locals (the same macro's variable in two blocks) that the SDK keeps paired where ours cross over (pos1 with
  the other block's pos2) were ONE variable at a wider scope. Here pos1, pos2, texCoords1, texCoords2 and scale moved
  to function scope (321 -> 36 lines). An address-taken function-scope local conflicts with everything, so it also
  stops later locals joining its slot: that is what put the tangent block's lightVector with the triangle tangents;
- a 4-byte "slot" whose refs*1000/size can't sort where it sits is half of an 8-byte local: du and dv were one
  RwV2d (dv's 2 references would have sorted it far below factor);
- the opposite also shows: an address-taken local that DOES share a slot with another block's local was declared in
  a block of its own. Moving normal from the macro's block to each loop's body changed nothing in the frame but
  fixed the last block's normal copy, which VC6 had scheduled into a cross-jumped tail.
To try conflict edits and walk moves before compiling, replay the hooked log (ptrace.py, wsim.py in the r26b helper
kit; fscore.py scores a frame against the SDK's slot list). The walk-move replay showed which variables needed to
swap list order; the scope change was what produced it.
