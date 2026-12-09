# 2026-11-14: solo73, RwPalQuantMatchImage from libGTASA's rows

**Done**
- `RwPalQuantMatchImage` (80bf20, palquant.c) matches. It was 16 off (12 instructions in each packed loop's store).
  libGTASA's line table for `_rwPalQuantMatchImage` has each packed loop written out (rows on separate lines, so not
  Android's MATCHPACKED macro), with each arm of the `x & 1` test two lines whose operation and store share a column:
  `*dstLinePixels &= 0x0f; *dstLinePixels |= nodeIndex << 4;` and `*dstLinePixels &= 0xf0; *dstLinePixels |= nodeIndex
  & 0x0f;`. VC6 gives the original's stores with those. The macro is gone, as the line table shows no macro there.
- `RwD3D9ChangeVideoMode` (7f8640): a note only. The zero written first in the first Reset's test gives the same 13
  bytes. The original's own `test eax, eax` after a fresh `xor edi, edi` shows that a zero already in a register doesn't
  turn a compare into `cmp eax, edi`.
- Read without a change: 752320, 7ee740, 81ea70, 7f5b10 (the global's web is split by colouring: vertexSize, prio 57,
  takes ebp ahead of it), 7ffff0 (the palette arm's frame variables). `RwPalQuantResolvePalette` (80af60) can't use
  libGTASA: its version is another algorithm (nVar, nCut, nVol, nAssign).

**Learned**
- libGTASA's rows tell a compound assignment from a written-out one in RenderWare code too, and the line numbers
  show whether a stretch of code was a macro (docs/symptoms/2026-11-14-1547-*).

**Next**
- The other RenderWare drafts whose units libGTASA has (bameshop's TriStripStripTris, bacamera's planes) can be checked
  for compound assignments and macro-free lines the same way.
