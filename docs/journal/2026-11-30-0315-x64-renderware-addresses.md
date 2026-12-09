# 2026-11-30: RenderWare's addresses in RwUInt32 (#4421, class B)

**Done:** RenderWare aligns and offsets pointers in `RwUInt32` (`((RwUInt32)p + 15) & ~15`), which drops an
address's top half on a 64-bit build. Under `GTA_PORT` those statements have a `uintptr_t` copy (`<stdint.h>`, as
Android's RWMBR has them), written out in place behind `#if !defined(GTA_PORT)` / `#else`:
- the free lists' entry alignment (bamemory.c, three places), also with the mask widened before `~`
  (`~((uintptr_t)alignment - 1)`, as Android's; a 32-bit mask would clear the top half);
- the pipeline heap's super block (p2heap.c);
- the skin's bone matrices and matrix cache (rpskin.c);
- the HAnim hierarchy's matrix array (rphanim.c, two places);
- the resource heap's first block (resmem.c);
- the DXT decompressors' block and pixel pointers (d3d9dxttex.c, six places; the Windows build's D3D9 driver).

RenderWare has no header of its own that every file reads (its types are the SDK's, in deps/), so there's no shared
pointer-sized type; each site is written out.

**Learned:** what's left of RenderWare's 64-bit warnings is harmless: stdkey.c and skind3d9.c subtract two truncated
addresses, which still gives the right small difference, and native.c keeps a material's index in its `RpMaterial *`
until it's resolved, which survives the round trip.

**Next:** class E (file formats read in place: col files, nodes*.dat, binary IPL, text.cpp's key array), then G (asm).
