# _rpD3D9GenerateVertexShader (dc1)

The D3D9 driver's vertex shader generator in d3d9vertexshader.c, the fourth of the five large RenderWare driver
functions that had no draft.

**Done**
- `_rpD3D9GenerateVertexShader` (75f0b0, 7232 bytes) is a draft. It works out where the descriptor's constants go
  (dispatch), writes the shader's assembly with `rwsprintf` into the static TextArray (declarations, the position
  and normal morphed or skinned, fog, vertex lighting four lights at a time or the normal maps' tangent space, and
  each effect's texture coordinates), and assembles it with `D3DXAssembleShader`. The code is the same statements in
  the same order as the original's, and ends 0x27 bytes before it (0x1bc9 to 0x1bf0). The comment says where it
  differs.
- The SDK's d3d9vertexshader.obj doesn't have the game's bytes for this function (as the file's header says), but
  its symbols name the function's statics: TextArray (4096 bytes), elements ("xyzw" as four chars), maskelements
  ("x" to "xyzw") and replicateelements ("xxx" to "www"). The draft's non-matching build needed aliases for all
  four, maskelements being `unk_87522c + 4`.
- To read the asm, a script turned each `rwsprintf` call into one line with its format string and arguments,
  with the strings taken from the data asm. The `db`-encoded jumps in the asm (`db 0E9h, ...`) have to be kept when
  filtering, as several of the shader's shared tails are reached through them.

**Next**
- `RwD3D9RasterStreamReadDDS` (sub_81f360) is the last of the five.
