# 2026-11-20: dat7, seven files' `.bss` by initialisers, function statics and the reverse order (#2746)

**Done:** seven files' `.bss` sections are the original's and `data-rows.py` placed them. Three `.rdata` header
constants and five `.CRT$XCU` entries came with them, and so did shopping.cpp's and Planes.cpp's, which were already
found but not yet placed.

| file | range | how |
|-|-|-|
| pathfind.cpp | 96ea98-977b9c | Android's definitions, in Android's order, with `= 0` on nine |
| ClothesBuilder.cpp | bbc8c8-bc12d4 | three reordered; `n` is RequestTexture's static |
| CutsceneMgr_overlay.cpp | bc1cf8-bc4040 | reordered, `= 0` on twelve, Camera.h first |
| AEPedSpeechAudioEntity.cpp | b613d0-b61c50 | reordered, two placeholders defined, Camera.h first |
| StencilShadows.cpp | c6a168-c6a89a | five reordered, two made Process's statics |
| TexturePool.cpp | c87c60-c87fe8 | the two `ToEmpty` counters made their functions' statics |
| Automobile.cpp | c1bfd0-c1c21c | reordered, Android's `fTestRotateAngle`, two made statics, Camera.h first |

**Learned** ([2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)):
under `/Yu`, a global with an initialiser of zero is still in `.bss`, but it comes after the plain globals, in
definition order, ahead of the header constants. pathfind.cpp's and CutsceneMgr_overlay.cpp's originals have such a
run, in Android's order, where the plain ones are reversed. The `= 0`s stand for what the PC binary shows. Android's
text has none (class K, #3296: text neither binary can spell out).

Globals that come after a file's dynamically initialised ones are function statics where one function reads each,
as osw.cpp's were. Each such global needs its config/aliases row renamed to the `__local_` static's name, or the link
can't find it.

**Per file:**
- **pathfind.cpp:** the definitions were spread over the file. They're one block after `ThePaths` now, in Android's
  order, with Android's `DummyResult`, `DetachedInfoForTileCars`, `DetachedInfoForTilePeds`, `TempExternalNodes`,
  `NumDetachedPedNodeGroups` and `NumDetachedCarNodeGroups`, which nothing on PC reads. `bDontBuildPaths` (96f016) is
  defined here too, `extern "C"` as Init_overlay.cpp declares it. Its alias row in Init_overlay.csv is gone.
- **ClothesBuilder.cpp:** `ms_pOldClothesState` goes ahead of `directoryBuffer` and `gBoneIndices` after them. `n` is
  read only by the PC-only RequestTexture, and the original has it after `gPlayerImageDir`.
- **CutsceneMgr_overlay.cpp:** `ms_pCutsceneObjects` is defined first. The file's own `bEverythingRemoved` goes ahead
  of the weapons, with `= false`.
- **AEPedSpeechAudioEntity.cpp:** `PAIN_CJ_STRAIN_VOLUME_OFFSET_FAT` and `PAIN_CJ_STRAIN_EXHALE_VOLUME_OFFSET_FAT` were
  externs into the asm. They're defined now, in the block with `tempTimeOffset`, which is defined first.
- **StencilShadows.cpp:** `nStencilShadowSlot` and `nStencilShadowFrame` (PC only, ours) are read only by
  `CStencilShadows__Process`. The count-fragile 710d50 still matches.
- **TexturePool.cpp:** `gTexturePoolToEmpty` and `gIndexBufferPoolToEmpty` are each read by one function. `= 0` doesn't
  work for them: it puts them ahead of the pools, which have constructors.
- **Automobile.cpp:** `fLineColChangeOffset` and `fSteerSquared` become statics of ProcessEntityCollision and
  ProcessControlInputs. The unread dword at c1bfd4 is Android's `fTestRotateAngle`: libGTASA has it with
  `nTestRotateAxis`, which PC's `.data` keeps, and nothing on either platform reads it. Android's `bHeliControl` (a
  bool, also unread) would fit in the padding, so whether PC has it isn't known.

**Gates:** see the pull request. data-coverage.py on 7e6d864f5 before and after: `.bss` 0x236b4 bytes in 56 files to
0x1223c in 47, `.data` 0x1d27 in 45 to 0x1c93 in 40, `.rdata` 0x1536 in 66 to 0x150a in 64. docs/data-map.md is
generated again on this tree.
