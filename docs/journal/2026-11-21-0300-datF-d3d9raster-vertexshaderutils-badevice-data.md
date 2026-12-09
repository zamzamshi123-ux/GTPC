# 2026-11-21: datF, d3d9raster.c's `.bss` and conversion table, d3d9vertexshaderutils.c's matrices, badevice.c's `_rwMsbBit` (#2746)

**Done:** the RenderWare-side data datD left. Each section's owner and names come from the SDK's own objects
(rwcore.lib's d3d9raster.obj and badevice.obj, rpworld.lib's d3d9vertexshaderutils.obj), and each is placed whole.

| file | range | what |
|-|-|-|
| d3d9raster.c (src/Game/RwStuff, cl 13) | b4e770-b4ea04 (`.bss`) | `_RwD3D9QuadVerts`, `_rwD3D9PixelFormatInfo`, `_RwD3D9RasterExtOffset`, `_RwD3D9CurrentRasterTarget`, the palette statics, `VideoMemoryRasters`, `VideoMemoryRastersFreeList` |
| d3d9raster.c | 85c670-85c6c8 (`.rdata`) | `_rwRasterConvTable`, the SDK object's eleven entries |
| AnimBlendAssociation.cpp | b4ea04-b4ea0c (`.bss`) | `MIN_HORIZONTAL_ACCEL`, then `gbInAnimCallback` in a section of its own (FAKEMATCH #3658) |
| d3d9vertexshaderutils.c (VC6) | 8d7390-8d7490 (`.data`) | `D3D9Transform`, `D3D9InverseTransform`, `D3D9InverseNormalizedTransform`, `D3D9NormalizedTransform`: static identities, as in the SDK object |
| badevice.c (VC6) | 8e2298-8e23b0 (`.data`) | the section grows by the SDK object's `_rwMsbBit[256]` after `engineTKList` |

- **d3d9raster.c.** The game's copy isn't the SDK object, but it keeps its names. The SDK object has
  `_rwD3D9PixelFormatInfo` (0x200) and `_RwD3D9RasterExtOffset` as commons. The game's copy has them in its own `.bss`,
  right after `_RwD3D9QuadVerts`. A C tentative definition is a common in cl 13 too, so they need a value. And
  zero-initialised globals come after the plain ones, in definition order, so every global after them needs `= 0` as
  well. Only `_RwD3D9QuadVerts` stays plain. These are class K notes (#3296, 2026-11-20 14:41Z). The order is the SDK
  object's, with the two former commons after the quad's vertices, except that the game's copy has
  `MaxPaletteIndexFree` (b4e9e8) ahead of `NumPaletteIndexFree` (b4e9ec), where the SDK object has them the other way
  round (+0x78/+0x74); the matched readers fix both addresses (aud13).
  `_RwD3D9CurrentRasterTarget` is a static in the SDK object. In the game's copy it isn't one: as a static, the code
  of D3D9RasterClearGeneric (4caea0) comes out with `ecx` where the original has `ebp` (4 bytes). So a static changes
  cl 13's register choice in a function that reads it.
- **b4ea00 is d3d9raster.c's.** It's `VideoMemoryRastersFreeList`, which only d3d9raster's code reads (4cb531 and
  others). AnimBlendAssociation.cpp's row used to start there with `gbInAnimCallback`, which matched only because both
  are zeros. That file's section really starts at b4ea04, with `MIN_HORIZONTAL_ACCEL` (its initialiser 84bed0 writes
  there). libGTASA's only variable between AnimBlendAssociation and AnimBlendUpdate is `gbInAnimCallback`
  (0x932094, next to `gpAnimBlendClump` at 0x932098), so b4ea08 is it. cl 13 puts it ahead of the header constant in
  every form tried (plain, `= false`, ahead of the includes, declared in a `GTASA_PCH_FILE` header), so it's
  `__declspec(selectany)`, which gives it a COMDAT section placed at b4ea08, tagged FAKEMATCH (#3658).
- **d3d9vertexshaderutils.c.** The SDK object's `.data` is the four matrices, each the identity and 16-aligned, in that
  order, with no other data, exactly the exe's 8d7390-8d7490. They were `extern` because the asm held them; defined
  `static` with their values, the object is the SDK's, and every function still matches.
- **badevice.c.** The SDK object's `.data` is `engineTKList` (0x18) and then `_rwMsbBit` (0x100), the table
  rwplcore.h's `RWBYTEFINDMSB` reads (`extern RwInt8 _rwMsbBit[]`). The exe's unlabelled 0x100 bytes at 8e22b0 are that
  table byte for byte. Nothing on PC reads it.

Rows, labels and asm cuts are by hand, as data-rows.py writes them (fm/datD's place.py for d3d9vertexshaderutils.c).
New `__local_` aliases name the new statics' labels, as the file's other statics have them.

**Not taken:** d3d9device.c (dat11), rpmatfx.c's and rpuvanim.c's `.bss` and the commons area (dat12), native.c (datE,
#3654).
