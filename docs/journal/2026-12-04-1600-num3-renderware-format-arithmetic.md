# 2026-12-04: (num3) RenderWare's format arithmetic explained (#4452)

num1's inventory left src/RenderWare's 1,283 bare literals, mostly format arithmetic that #4550 explained in its
journal but not in the code. num2 started this and was paused; num3 moved its uncommitted edits onto current main,
reviewed them and finished them.

## Done

- Named, all invented and marked `real name unknown`:
  - cpuext.c: cpuid 1's feature bits `CPUIDFEATUREMMX` (edx bit 23), `CPUIDFEATURESSEORSSE2` (bits 25 and 26) and
    `CPUIDFEATURESSE2` (bit 26).
  - d3d9device.c: `D3D9NUMBACKBUFFERFORMATS`, BackBufferFormats' size and the four loops over it.
  - d3d9dxttex.c: `DDS_RMASK_8888`, `_565`, `_1555`, `_4444`, `_332`, `_L16`, `_L8`, `DDS_AMASK_A8L8` and `DDS_MASK_10`,
    the channel masks RwD3D9RasterStreamReadDDS tells the uncompressed formats apart by.
- Explained with a comment where the numbers are the format's own: cpuid's leaves and the Windows versions (cpuext.c),
  the quantiser's four channels (palquant.c), the pixel conversions' masks and shifts (d3d9convrt.c, d3d9dxttex.c),
  the D3DDECLTYPEs' ranges (d3d9vertexdeclaration.c, skind3d9instance.c), the vertex shader version's bytes, MXCSR's
  flush-to-zero bit, the frustum's corner and plane indices (bacamera.c), image depths and row padding (baimage.c),
  the BMP headers' offsets (rtbmp.c), the uv animation's affine key (linear.c), the tri-stripper's triangles, bitsets
  and cost weights (bameshop.c), and two buffers' sizes (batextur.c, nodeD3D9SubmitNoLight.c, d3d9dxttex.c).

`tools/bare-literals.py src/RenderWare`: 1,283 → 1,250 counted (masks 217 → 188, loops 21 → 17); the rest of these
files' literals are covered by the block comments, which the scan doesn't see.

## Decided

- The DDS masks' comment no longer says the DDSPF_* tables have the same values: they share only the 8888, 1555 and
  565 ones (DDSPF_A4R4G4B4's red mask is 0xf000, the reader tests 0x0f00).
- `#define`s only, no new includes. Same bytes.
