# 2026-11-30: (mrw) magic numbers: RenderWare's heaps, images, strings, tristrips and all-in-one nodes (#4550, part of #4452)

## Done

- The files x6c's #4552 held during the first RenderWare PRs, plus the two all-in-one nodes the driver PR left:
  - baimage.h/.c: the format extension length (`rwIMAGEFORMATEXTENSIONLENGTH`, also the room RwImageFindFileType's
    path search leaves), the gamma table size, the path's and scratch memory's first sizes, RwImageRead's path room, and
    ImageCopy's depth-pair switch as `IMAGECOPYDEPTHS(src, dst)`.
  - p2heap.c: the free block list's growth, the super block's and blocks' alignment masks, the smallest block and heap,
    the split threshold and HeapGrow's message buffer.
  - resmem.c: the alignment mask, smallest block and split threshold; the enum's force-int value is rwplcore.h's
    `RWFORCEENUMSIZEINT` (it was 2147483647).
  - rwstring.c's read buffers, bamemory.c's master free list block size.
  - bameshop.c: the trial passes (`currentAttempt < TRISTRIPNUMTRIALS`), the neighbour bins, the winding swap
    (`winding ^ TRISTRIPWINDINGSWAP`), the taken-triangle index, the new header's fill, and `RwInt32MINVAL` (rwplcore.h)
    for `-0x7FFFFFFF - 1`.
  - nodeD3D9AtomicAllInOne.c and nodeD3D9WorldSectorAllInOne.c: the declaration buffer, the constants kept back from
    the lights and fog, and the dispatch's "no offset yet".
- All new names are invented, marked `real name unknown`; the SDK's public headers and Android's RWMBR have none of them.

## Learned

- An enum's force-int value can be the SDK's own `RWFORCEENUMSIZEINT`, and a `case` label a macro of constants: both
  are constant expressions with the literal's value and type, so the build stays `matches`.

## Next

- Left: d3d9dxttex.c (DXT block arithmetic: bit fields and colour interpolation weights), the `(x + 31) & ~31`-style
  sums' own arithmetic, bit-array indexing (`>> 5`, `& 31`, `0x80 >> j`), p2dep.c's all-ones masks, `+ 6` strip room
  in bameshop.c, and the D3DDECL_END stream 0xff.
