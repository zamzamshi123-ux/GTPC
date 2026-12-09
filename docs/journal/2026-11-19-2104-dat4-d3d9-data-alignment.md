# 2026-11-19: dat4, d3d9device.c's `.data` and d3d9vertexshaderutils.c's `.rdata` placed (#2746)

**Done:**
- **d3d9device.c:** `RwD3D9SetTransformWorld`'s `d3dMatrix` is `__declspec(align(8))`, not 16. rwcore.lib's
  d3d9device.obj says so: its `.data` is `IMAGE_SCN_ALIGN_8BYTES`, 0xf8 bytes, `rwD3D9DriverDevice` at +0x80 and
  `d3dMatrix` at +0xb8, as the exe has them (8e2418, 8e24d0). With 16 cl padded it to +0xc0. The 8 still gives the
  function its ebp frame, so it matches as before. `data-rows.py data` placed the file's `.data` (8e2418-8e2510), and
  `asm/data/008e2418_AmbientSaturated.asm` is gone.
- **d3d9vertexshaderutils.c** has its RCS id, `@@@@(#)$Id: //RenderWare/dev/rwsdk/world/pipe/p2/d3d9/d3d9vertexshaderutils.c#1 $`
  (875370), and `D3D9IdentityMatrix` is `__declspec(align(16))`. rpworld.lib's object has `.rdata` 16-aligned with the
  matrix at +0x60, after the id's 0x53 bytes; 4-aligned put it at +0x58. `data-rows.py --grow` moved the row from the
  matrix (8753d0) to the id, and `asm/rdata/00875370_a____IdRenderwareDevR.asm` is gone.

`asm/data`: 0x2345 bytes in 68 files to 0x224d in 67; `asm/rdata`: 0x1a56 in 82 to 0x19f6 in 81 (data-coverage.py,
on c9df14536).

**Learned:** for a RenderWare file's layout, read the SDK object first (`llvm-readobj --sections`, `llvm-objdump -t`
on the member of `deps/rw36/.../rwcore.lib` or `rpworld.lib`): the section alignment says what the statics are
declared with.
