# CalculatePerturbedUVs (dc1)

The bump map pass's vertex generation in effectPipesD3D9.c, the third of the five large RenderWare driver functions
that had no draft.

**Done**
- `CalculatePerturbedUVs` (8149e0, 4672 bytes) is a draft: 0x1234 bytes against 0x1240, the same flow and calls. It
  finds the light (an RpLight on the bump map's frame, or the camera's frame), takes it into object space, locks the
  vertex streams, finds each element in the vertex declaration, and writes a 44-byte vertex for each of the
  instanced data's vertices: from the vertex data's tangents where there are some, or else from each vertex's
  triangle (a list or a strip), through the index buffer or not. The two triangle paths are the same code in the
  asm, so they share a macro here (CALCULATEBUMPEDVERTEX). The return type is RwBool (it returns 1), where the old
  declaration had void.

**Learned**
- The original computes `data + i * stride` with an `imul` at each read in every loop, and keeps the loop counter in
  the same stack slot as the declaration count GetDeclaration writes. With one counter for everything, its address
  passed to GetDeclaration, VC6 does the same; with a counter for each loop it strength-reduces the reads into
  pointers and the function is 0x157 bytes bigger.
- Variables the original leaves unset on a path (the triangle's other two indices when the primitive is neither a
  list nor a strip) are loaded from a stack slot before the loop (`mov esi, [esp + 0x68]` three times).

**Next**
- `rpD3D9GenerateVertexShader` (75f0b0) and `RwD3D9RasterStreamReadDDS` (sub_81f360, the SDK's name).
