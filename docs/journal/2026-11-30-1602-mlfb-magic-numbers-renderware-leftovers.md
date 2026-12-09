# 2026-11-30: (mlfb) magic numbers: RenderWare's DXT blocks and vertex shader constants (#4550, part of #4452)

## Done

The files `mrw` and `mrwd` left for a later pass. Every name is a `#define` local to its unit, except the shared
constant buffer's size, which goes in d3d9vertexshader.h. Neither the RW 3.6 SDK headers nor DirectX 9's name these
quantities. d3d9types.h has the `D3DFMT_DXT*` FourCCs, which the file already uses, but no block sizes. d3d9caps.h has
no vertex shader constant count. So the names are invented in the driver's style and marked `real name unknown`.

- **d3d9dxttex.c (103 sites).**
  - A block's texels: `DXTBLOCKWIDTH`/`DXTBLOCKHEIGHT` (4) and their shifts (2). These cover the colour and alpha
    block rows, the decoders' loops and row steps, the block counts, the destination offsets (`i * (DXTBLOCKWIDTH *
    4)` for the old `i * 16`) and RwD3D9RasterStreamReadDDS's skip, lock and alpha scan sizes.
  - A block's bytes: `DXT1BLOCKBYTES` (8) and `DXTALPHABLOCKBYTES` (16, DXT2 to DXT5), with their shifts 3 and 4.
  - The index fields: `DXTCOLINDEXBITS`/`MASK` (2, 0x3), `DXTALPHAINDEXBITS`/`MASK` (3, 0x7, and `gAlphas[1 <<
    DXTALPHAINDEXBITS]`), and `DXTEXPLICITALPHABITS`/`MASK` (4, 0x000f).
- **d3d9vertexshader.c/.h (75 sites).**
  - `_rxD3D9VertexShaderConstants[D3D9VSCONSTANTSBUFFERSIZE]` (128), in the header the all-in-one nodes include.
  - The constants each light type takes, `D3D9VSDIRECTIONALLIGHTCONSTANTS`/`POINT`/`SPOT` (2, 2, 4). The point and
    spot lights come in groups of `D3D9VSLIGHTSPERGROUP` (4), each group after its radii constant: the `(n + 3) /
    4` round-ups, the `& 3` tests and the generator's group loops.
  - The effects' constants. `D3D9VSBUMPMATRIXCONSTANTS`, `ENVMATRIX` and `UVANIMMATRIX` are 2 each, and
    `CUBEMATRIX` is 3. `D3D9VSCUBEMAPCONSTANTS` is the camera position plus the cube matrix. The cache's
    `D3D9NumConstantsEffect` table is written as their sums (BUMPENVMAP 2 + 2, BUMPCUBEMAP 2 + 4), and the setters'
    counts and offsets and the generated shaders' register offsets follow.
  - The spot cone's `D3D9VSSPOTCONEMARGIN`/`MAXCOS` (0.001f, 0.999f), the exponential fog's `D3D9VSLOG2E`, and
    TextArray's `D3D9VSTEXTSIZE` (4096).
- plugin/uvanim/stdkey.c has no bare literal left. Its sizes are already `sizeof` expressions, so nothing changed.

## Learned

- A name only keeps the bytes for certain when it is a token-for-token stand-in, or when the new operand is a
  constant expression of its own. So `(n + (D3D9VSLIGHTSPERGROUP - 1))` keeps its brackets (`n + 4 - 1` parses as `(n
  + 4) - 1`), and the same goes for `offset + (D3D9VSBUMPMATRIXCONSTANTS + 1)` and `i * (DXTBLOCKWIDTH * 4)`.
- The spot cone's 0.999f stays a literal of its own rather than `1.0f - margin`. VC6 might keep that folded constant
  as a double and compare against a qword.

## Next

- Left as format arithmetic, as `mrw` left it: the 565 channel expansions (`<<= 3`, `<<= 2`), DXT5's interpolation weights
  (/7, /5), the 24-bit halves of DXT5's alpha indices (`stuff[3]`), the transparent index 3, the RGBA shifts and the
  DDS header layout.
- Left: the shader text's own register numbers (`c[4]`, `c[5]`, `v5`, `i + 5`). They sit inside format strings, so a name
  would only cover half of them.
