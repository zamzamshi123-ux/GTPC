# 2026-11-30: (mrw) magic numbers: RenderWare's core and world (#4550, part of #4452)

## Done

- Named with `#define`s, in RenderWare's own style (`rw`/`rp` prefixes, no underscores), at the top of each unit or in
  its private header: none of these has a name in the RW 3.6 SDK's public headers or Android's RWMBR, so every one is
  marked `real name unknown`; the comments say which SDK names they sit next to.
- src/: the camera's default clip and fog planes, its screen-Z inset and its frustum's planes and corners
  (`rwCAMERANUMFRUSTUMPLANES`/`CORNERS` in bacamera.h, which baworobj.c now includes too); the texture stream's
  addressing and flag shifts beside rwcore.h's masks, its name buffers and the dictionary's 16-bit count; batextur.c's
  mip level and palette sizes and the mismatch sentinel; RwRasterLock's mip level shift; the matrix tolerances; the
  core error code bit; RwSList's start size and growth; the square root tables' layout and bit patterns;
  RWLIBRARYIDPACK's reverse in babinary.c (`RWLIBRARYIDUNPACKVERSION` and friends); Im3D's vertex limit; the radix
  sort's stack and partition size. badevice.c registers the chunk group module with `sizeof(RwFreeList *)`, its globals.
- world/: the world's and geometry's texture coordinate set mask and shift (beside rpworld.h's `rpWORLDTEXCOORDSETS` and
  `rpGEOMETRYTEXCOORDSETS`), stream versions 0x34003 and 0x30300 as `rwLIBRARYVERSION34003`/`30300` (rwplcore.h's
  pattern), the light stream's type shift, the geometry's vertex limit, no-material index and bounding sphere slack, the
  atomic stream's struct size (`rwCHUNKHEADERSIZE + sizeof(_rpAtomicBinary) + rwCHUNKHEADERSIZE`, 0x28), free list block
  sizes given as literals, native.c's declaration buffer and bapipew.c's corner bits in SortVert's faceIndex.

## Learned

- The SDK's public headers name very little of what RW's own units use: their masks (`rwTEXTUREADDRESSINGUMASK`,
  `rpGEOMETRYFLAGSMASK`) but not the shifts, and their own macros shift by bare 8/12/16 too.
- Defines don't move RW's VC6 objects; the build stays `matches`.

## Next

- Left as obvious arithmetic or data: pixel and channel shifts, 0xff bytes and opaque alpha, 16-bit halves of the
  streamed triangle words, frustum corner and plane indices, image depths (4/8/32), `(x + 3) & ~3` alignment, the
  degrees-to-radians 180, data tables (badevice.c's `_rwMsbBit`).
- The files x6c's #4552 held while this was done (baimage.c, p2core/p2define/p2dep/p2heap.c, bamemory/bastream/resmem/
  rwstring.c, bameshop.c) come in a second PR.
