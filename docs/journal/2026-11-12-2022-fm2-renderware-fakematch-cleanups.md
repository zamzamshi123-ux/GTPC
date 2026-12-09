# 2026-11-12: RenderWare FAKEMATCH cleanups under VC6 (fm2)

**Done**
- Natural forms that match (tags removed):
  - #1876 `RxPipelineNodeCloneDefinition` (8059c0, p2define.c): the index starts at `(RwUInt32)-1` and is tested once,
    `if (clusterindex == (RwUInt32)-1) result = _NodeClone(...)`; VC6 threads the not-found path straight to a second
    clone call, as the original. `cluster2add == NULL || search == -1` in one test matches too.
  - #1867 `SkinFindNumUsedBones` (7c70c0, rpskin.c): the weight tested as `!= 0` keeps it out of line in its three
    callers; the `shift` local is gone.
  - #1967 `RxHeapAlloc` (809aa0, p2heap.c): Android's direct returns with `while (--n != 0)` keep it a call in
    `RxHeapRealloc`; the result local is gone.
  - #1902 `SkinGeometryWrite` (7c6c30, rpskin.c): each branch's writer called in its `if`, as the function's other
    writes are; the `success` local is gone.
  - #1649 palquant.c: every helper is static, as in the SDK's object. The drafts that call them (assignindex,
    addvolume, RwPalQuantResolvePalette, RwPalQuantMatchImage) are compiled in the matching build, not linked, so VC6
    emits the statics; all 15 matched functions still match, `RepresentativeColor` too as a static. Two alias rows
    renamed to the statics' local symbols (`addvolume`, which `FindBestCut` calls, and `RepresentativeColor`).
- Untagged with the binary's evidence:
  - #1852 `EngineOpen` (badevice.c): the original reloads `RwEngineInstance` after the copy for the register request's
    arguments and fills edi from the register the global was stored from; Android's `instance` forms are 8 and over
    100 bytes off.
  - #1838 `PipelineCalcNumUniqueClusters` (805950): the loop's back jump lands on `mov ebp, edi`, the copy at the top.
  - #1854 `_rpTriStripMeshCreate` (75c660): VC6 keeps a compare's operands in source order (`cmp eax, esi` is the
    index first), and the `nextEdge` store sits between the two `RwMalloc` calls.
  - #1920 `_rxSelectionSort` (810630): `cmp ebp, 1 / jbe` is `<= 1`, `je` is `!= 0` (Android's DWARF column 41 fits
    either operator), and the scan's start is kept in ebx across the outer loop.
  - #1875 `StringCompare` / `RwTexDictionaryFindNamedTexture`: the original branches on the last compare (Android's
    returned compare gives sete), and takes the name from the texture pointer (`lea eax, [ebx - 8]`,
    `lea ecx, [eax + 10h]`; Android's gives `lea ecx, [ebx + 8]`).
- Left: #1893 (`RwTextureCreate`'s store order): 313 orders of the six stores and two macros with `filterAddressing`
  before both macros; three match standalone, all with `refCount` before `filterAddressing`, and only the current one
  matches the inlined copy too. #2045: the free lists as statics at the top (as the SDK's object has them, `b`) in all
  six orders with `textureModule`, and as externs at the top: 1 byte each.

**Learned**
- docs/symptoms/2026-11-12-2022-vc6-an-explicit-compare-with-zero-is-the-inliners-one-node-more.md
- Several VC6-era tags were measured against Android's form only: comparing the original's instructions with what
  Android's form compiles to (operand order, constants, where a copy lands) often shows which form the original had.
