# 2026-11-16: `_rpD3D9VertexDeclarationInstTangent` (754e20), normalise loop and frame rules (r754)

**Done**
- 754e20 is now 80 instructions off its SDK object with registers and esp slots masked (86 before). The SDK object
  (rpworld.lib's d3d9vertexdeclaration.obj) is byte-identical to the exe. The normalise loop now matches it
  instruction for instruction because it goes through a pointer local, `RwV3d *tangent = &tangents[i];`. That is the
  same shape as [2026-11-12-0341](../symptoms/2026-11-12-0341-vc6-reaches-a-structures-arrays-through-locals-the-source-had.md).
  Any pointer form gives the same bytes: a walking pointer, a function-scope pointer, or
  `_rwV3dNormalizeMacro(recip, tangent, tangent)`. Indexing `tangents[i]` directly gave the two shapes r26b reported:
  it multiplies x*x before y*y, and it loads x before scaling it by recip.
- Applied #2953's frame rules. The SDK's frame has one variable per slot: no twins and no 8-byte half. Its locals come
  to 0x50 bytes, under the 128 at which VC6 sorts the slots, so their order is the reference-list order and follows
  the colouring. No declaration scope moved a byte: function scope against block scope for every local, one `tangent`
  shared by the three blocks, cp per block.

**Learned**
- Under 128 bytes of locals, VC6 doesn't sort the frame, so "a slot that can't sort where it sits" can't be tested
  with refs*1000/size. Run the frame hook's list order (fsim) instead.
- These made no difference: the prologue's size, hint, numVerts and memset forms; the x block's tangent as (1/x)*y,
  through a recip local, or as `tangent *= cp.y`. Writing cp.y / cp.x loses the 1.0 load, and reordering the arms'
  index loads makes it worse (84-95).

**Next**
- All colouring. In the SDK, tangents loses its register in the triangle body: ebx is spilled to [esp+2ch] after
  RwMalloc and reloaded before the x block. That frees ebp for c*12 and lets the strip arms' minVert be cut into
  reloads, and the last RwEngineInstance load then takes ecx. Here tangents holds ebp for the whole function: prio
  466, the seventh node coloured, after a, b, c and the three *12 temporaries.
- Kit: /home/owner/.cache/gtasa-pc/helpers/r754/. var.py takes variant files (vn.py, vn2.py, vs.py, vp.py, vx.py,
  va.py), d.sh prints a variant's masked diff, and vc.sh must also be copied to build/r754/. Apply hk6 before running
  var.py -f, and restore it afterwards.
