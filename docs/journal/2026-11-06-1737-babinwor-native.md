# 2026-11-06: babinwor and native

**Done:** of #348's eight functions, `_rpBinaryWorldClose`, `_rpBinaryWorldOpen`, `_rpGeometryNativeSize` and
`_rpWorldSectorNativeSize` match. `_rpGeometryNativeWrite`, `_rpGeometryNativeRead`, `_rpWorldSectorNativeWrite` and
`_rpWorldSectorNativeRead` are drafts.

**Learned:** the SDK's `rpworld.lib` has every one of them with the game's bytes, in `babinwor.obj` (the first two) and
`native.obj` (the D3D9 driver's `world/pipe/p2/d3d9/native.c`, the other six), both stamped 48 build 9044. PC's
`_rpBinaryWorldOpen` doesn't store `globalsOffset`. The six native functions are D3D9 code that Android doesn't have:
they write the instance data, the vertex declaration's elements (`GetDeclaration`, at most 20) and the locked contents of
the index buffer and the two vertex buffers after a platform ID of 9 (`rwID_PCD3D9`), and read them back into new
buffers. What's left in the drafts is that compiler's: separate epilogues for the early returns of the writes, the
registers of the material loops' arguments, where the reads' shared failure return goes, and a few of a frame's slots.
cl unrolls the loops over the two streams, so they're `do`/`while`s (FAKEMATCH #440). See `docs/symptoms/`.

**Decided:** the six native functions went to `src/RenderWare/world/pipe/p2/mbr/native.c`, after Android's path and next to
#421's `wrldpipe.c`, rather than `babinwor.c`. `binWorldModule` and `Id` are static in the SDK's objects: `binWorldModule`
is external (#404), aliased to `unk_c94c1c + 4` as no label sits at `c94c20`, and `Id` is only declared, as its asm label
`_Id` is its C name. D3D9's types and interfaces are declared in `native.c`, cut to what it uses. The reads'
`if (created || !failed)` is what the game does: a stream whose buffer can't be created is skipped, unless the stream
before it was read, and then it's locked and read into anyway.

**Next:** the drafts would need cl to keep separate epilogues and different registers; nothing tried in the source did.
