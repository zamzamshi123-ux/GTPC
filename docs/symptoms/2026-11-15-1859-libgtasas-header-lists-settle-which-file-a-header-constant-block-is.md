# libGTASA's header lists settle which of two files a header-constant block is

Folded into docs/decompiling.md#static-initialisers on 2026-11-15.

Family: data

**Symptom:** a header-constant initialiser (`fld [0.005]; fmul [1/16]; fstp [x]`, Camera.h's MIN_HORIZONTAL_ACCEL, or
handlingMgr.h's five after it) sits between two files' blocks in `.text$yc`, and its `.rdata` and `.bss` fit two
candidate files equally: the block's constants are an object's FIRST `.rdata` (for 266 of the 282 files with a block, the
label before its `MAX_HORIZ_MOUSE_ACCEL` is another unit's or unnamed; most of the 16 others are a string or a GUID defined ahead of
the include), so a block just before a file's vtable can be that file's or the previous, data-less file's.

**Try:** compare the candidates' compile units in libGTASA's DWARF (`llvm-dwarfdump --debug-info` on
`../gtasa-android/lib/armeabi-v7a/libGTASA.so`, the set of game headers in each unit's `DW_AT_decl_file`s) with the
units whose blocks are already accepted. 84d330 (AEWaterCannonAudioEntity.cpp or AEWaveDecoder.cpp): every one of
AEWaterCannonAudioEntity.cpp's six nearest units by that set has a block on PC (AEDoorAudioEntity.cpp, the nearest, has
the same lone MIN_HORIZONTAL_ACCEL), while AEWaveDecoder.cpp's are the decoders and loaders (AEDataStream,
AEStreamingDecoder, AEStreamingChannel, AEBankLoader), none of which has one; it matched in AEWaterCannonAudioEntity.cpp.
It doesn't help for code-less files: lightning.cpp's and TaskCounter.cpp's units list no game header at all, yet both
have blocks, so netload.cpp's empty list doesn't rule it out against network.cpp (84f9a0-84fa40), nor MapStats.cpp's
against ModelIndices.cpp's (84e110).
