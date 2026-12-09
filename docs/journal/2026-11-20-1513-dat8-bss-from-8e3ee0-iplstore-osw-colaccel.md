# 2026-11-20: dat8, `.bss` from 8e3ee0, with IplStore.cpp, eecdstream_osw.cpp, Building.cpp and ColAccel.cpp (#2746, #3017)

**Done:** four files' `.bss` sections are the original's, and `data-rows.py` placed them: 0xa08 bytes of asm/bss and
ColAccel.cpp's `.CRT$XCU` entry (8a4e40, 0x18 bytes of asm/data). Two asm files are gone, and asm/data's
008e3ee0_unk_8e3ee0.asm is asm/bss's now.

| file | range | how |
|-|-|-|
| Building.cpp | 8e3ee0-8e3ef8 | the header constants, no source change |
| IplStore.cpp | 8e3ef8-8e3fe0 | `ppEntityIndexArray` ahead of `numEntityIndexArrays`, `m_onlyBB = false` |
| eecdstream_osw.cpp | 8e3fe0-8e48a0 | Android's definitions in Android's order, PC's among them, `lastPosnRead = 0` |
| ColAccel.cpp | bc4090-bc40d8 | Android's definitions, `= 0` on seven; #3017's static is a dead `new[]` |

**The tool (dat7's lead 1):** `.bss` starts at 8e3ee0, not at 8e4000
([2026-11-20-1513](../symptoms/2026-11-20-1513-the-bss-starts-at-8e3ee0-inside-the-data-sections-file-bytes.md)).
Microsoft's linker puts it at the end of `.data`, and the exe's file has its first 0x120 bytes, as zeros, up to
`.data`'s file alignment. So:
- data-coverage.py takes the zeros at the end of a section's raw bytes as uninitialised;
- build.py's matching build starts its `.bss` output section at 8e3ee0, where delayimp's data ends;
- 008e3ee0_unk_8e3ee0.asm moves from asm/data to asm/bss, with its bytes as `dup (?)`.

ld takes the unaligned section, and the exe comes out the same, as fix-pe-header.py replaces the headers.
eecdstream_osw.cpp's section ran over 8e4000, from asm/data into asm/bss, so it couldn't be placed before.

**Per file:**
- **IplStore.cpp:** the original is the plain ones reversed (`entityAreaCode` to `ms_pPool`), then `m_onlyBB` (8e3fb4),
  the header constants and `gIplPosn`. Android has `ppEntityIndexArray` last but one, after `ppEntityArrayToUpdate`.
  `m_onlyBB`'s `= false` is class K (#3296).
- **eecdstream_osw.cpp:** the original runs forward from `streamCreateFlags` (8e3fe0) to `gCdImageNames` (8e4098), then
  `lastPosnRead` (8e4898). dat7 found that would need initialisers on all thirteen. It's also Android's first seven in
  Android's order reversed, with PC's five among them: `openStreamCount` after `gCdImageNames`, `streamingThreadId`
  after `cdSemaphore`, and `overlappedIO`, `streamingInitialized`, `streamCreateFlags` after `gChannelRequestQ`. So only
  `lastPosnRead`, Android's last, needs `= 0`, and PC's three lose the `= 0` and `= FALSE` they had.
- **ColAccel.cpp (dat7's lead 2):** the original is `m_colBounds` to `m_iCachingColSize` reversed, then `m_iCacheState`
  to `m_iNumColBounds` in definition order, so those seven get `= 0` (K), then the header constants. #3017's
  `unusedColAccelItem` put a 32-byte object after them, where the original has none. The static is now Android's own
  `new CColAccelItem[m_iCachingColSize]` at the end of startCache, under `if (0)`, as r7 measured on #3017: the same
  object code, with the constructor's copy where it was. It stays tagged FAKEMATCH (#3017), as the `if (0)` is invented.

**Gates:** see the pull request. data-coverage.py on 8d3e2a6ce before and after (the 0x120 bytes that moved from
asm/data to asm/bss count in `.bss` after):
- `.bss`: 0xf6e4 bytes in 41 files before, 0xedfc in 39 after;
- `.data`: 0x1c8b in 40 before, 0x1b53 in 38 after;
- `.rdata`: unchanged at 0x150a in 64.

docs/data-map.md is generated again on this tree.
