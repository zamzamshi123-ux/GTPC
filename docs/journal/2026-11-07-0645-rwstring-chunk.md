# 2026-11-07: the rwstring chunk, which is seven RenderWare files

**Done:** #380's 67 functions are eight objects of the SDK's `rwcore.lib`, each byte-identical to the game: `src/plcore/`'s
rwstring.c (11), rwgrp.c (11) and bacolor.c (2), `src/baresamp.c` (3), `driver/common/`'s palquant.c (19), ssematml.c (14)
and cpuext.c (6), and `driver/d3d9/nodeD3D9SubmitNoLight.c`'s `_rwD3D9Im3DRenderClose` (1, the last function, filed here by
position). 45 match: rwstring 10, rwgrp 10, bacolor 2, ssematml 14, cpuext 3, palquant 5, and `_rwD3D9Im3DRenderClose`.
Drafts: `_rwStringStreamFindAndRead`, `RwChunkGroupBeginStreamWrite`, `_rwCPUHave3DNow` and baresamp's three. rwgrp's names
come from the SDK header and its object's symbols, as Android has no rwgrp; the placeholders `sub_80a810`..`sub_80a9f0`,
`sub_80aa60`/`70`, palquant's `sub_80…` and `sub_80dfb0` are the SDK object's names, matched by bytes.

**Learned:** the SDK object tells which file a function is in, its name, and its statics' names: compare its relocation-masked
bytes against the game's for every function of a chunk before writing anything. Hand-written SSE and cpuid code is inline
`__asm`, and transcribing the object's disassembly matches, frame and all (symptoms). Android's palquant.cpp is another
version (fixed depth 5, its own structures); PC's follows the SDK header's `RwPalQuant`. Several of the rest are the 9044
compiler's own habits that cl 13 doesn't share (symptoms): a value in edx across a same-file call, a self tail call, bit 31,
x87 operand order.

**Next:** in asm still: cpuext.c's `_rwCPUGetCPUName` (0x55a) and `_rwCPUGetOSName` (0x21b), mostly C with cpuid blocks
(GetCPUName inlines a helper with an `__asm` block, which would have to be written out by hand), and palquant's
`RwPalQuantAddImage`, `LeafAddPixel`, `RwPalQuantResolvePalette`, `assignindex`, `addvolume`, `StatsAdd`, `FindBestCut`,
`CalcNodeWeights` and `RwPalQuantMatchImage`, mostly x87 code. `AllocateToLeaf` and `CountLeafs` already match but are
static and wait for their callers; `ExtractNodes`, `RepresentativeColor` and `GetIndex` are written as drafts in the source,
unrecorded for the same reason.
