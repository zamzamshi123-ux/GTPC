# VC6: which register a kept plugin-globals sum loads its two halves into follows pushed globals' symbol numbers

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: data

**Symptom:** a RenderWare `RWxxxGLOBAL(...)` sum (`RwEngineInstance` plus the module's `globalsOffset`) that VC6 keeps in
a register comes out with its two loads in the other registers: `mov edx, [RwEngineInstance]; mov eax, [module];
add eax, edx` where the original has `mov edx, [module]; mov eax, [RwEngineInstance]; add eax, edx`, or
`mov ecx, [RwEngineInstance]; mov edx, [module]; lea eax, [ecx + edx]` where the original has
`mov ecx, [module]; mov edx, [RwEngineInstance]; lea eax, [edx + ecx]`. The sums only used as an address mode
(`[edx + ecx + 0xc]`) are fine. The tools report one byte (the `lea`) and two relocations "at both", as the module and
the engine pointer are at the same offset of their sections. Seen in `_rwTextureOpen` (7f3ea0, batextur.c), whose free
list test and `rwLinkListInitialize` of `texDictList` are those two sums, after forty-odd forms of the sum, the list init
and the tests had left it alone.

**Seen**, in a copy of batextur.c's head and `_rwTextureOpen` compiled with VC6 at `/O2 /G5 /Ob2`:

- With the two `RwFreeListCreateAndPreallocateSpace` calls written as `mk(1)` and `mk(2)` both sums come out as the
  original's; with only one call's real arguments, only the other sum does. Constant arguments (`1, 2, 3, 4, 0, 5`) are
  fine, as is `&_rwTexDictionaryFreeList` alone; the module's sizes and the free lists' globals are what flip it.
- Extern pads ahead of the file's globals cycle with period 64: 0-35 give the draft's pair, 45-49 the original's pair,
  others one of each. Pads ahead of `textureModule` alone, or ahead of the dummy dictionary, change nothing; pads
  ahead of `_rwTextureFreeList` move the `lea`, and ahead of `_rwTexDictionaryFreeList` move the test. So it's the two
  free lists' addresses, pushed as arguments, whose temporaries' buckets decide (the mechanism docs/decompiling.md's
  symbol numbers section describes, which VC6's C2 shares).
- In the real file, the two free lists declared just ahead of `_rwTextureOpen` (their only user) match it with 0, 4, 12 or
  60 pads, and not 8 or 16-56. Nothing else in batextur.c changes.

**Try:** when a RenderWare draft has a kept sum's loads in the other registers, sweep pads ahead of each global the
function pushes or reads, one declaration at a time (or `tools/il-dump.py` and the logging VC6's `constant` lines), to find
whose bucket matters, then move that declaration rather than padding. It's a FAKEMATCH (#2045 for `_rwTextureOpen`), as
the original's headers numbered everything differently.

**Not this:** `_rwD3D9CameraClear` (7f7730)'s one byte, `[eax + ecx]` for the original's `[ecx + eax]` in the same
registers, doesn't move with pads ahead of the function (0-63) or ahead of `d3d9raster.h` (0-63), so it's a different
mechanism (see its draft's comment).
