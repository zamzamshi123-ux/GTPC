# 2026-11-12: lo1, CFileMgr::GetDVDLayer1Start (407050)

**Done:** 407050 (`mov eax, ds:[ms_layerStart]; ret`, filed under Vector.cpp) sits right after streaming.cpp's copy of
`CFileMgr::IsDVDDualLayer` (407040), and Android's fileMgr.h declares `GetDVDLayer1Start()` right after
`IsDVDDualLayer()`. With `static uint32 GetDVDLayer1Start() { return ms_layerStart; }` in FileMgr.h and
`CStreaming::GetCdImageOffset` reading the layer start through it, streaming.cpp emits the copy, it matches at 407050, and
`GetCdImageOffset` (407860) still matches. It also answers Android's note that streaming.cpp reads the private
`ms_layerStart` with no friend in the DWARF: the original goes through the getter.

**Decided:** the new declaration flips Stats.cpp's pad: `CStats::FindCriminalRatingString` (55a210) differs in 3 bytes
(file offsets 0x15a40f, 0x15a415, 0x15a433), and nothing else does. As the pads are the maintainer's, it's in a pull
request of its own, with the declaration kept in the shared header.
