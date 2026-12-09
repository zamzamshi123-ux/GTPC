# 2026-11-09: Game/ModelInfo/ClumpModelInfo.cpp copies other files emit (#91)

**Done:** 6 functions of #91 (Game/ModelInfo/ClumpModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CClumpModelInfo::CClumpModelInfo` (4c56f0, from ModelInfo.cpp), `CClumpModelInfo::~CClumpModelInfo` (4c5750, from ModelInfo.cpp), `CClumpModelInfo::GetAnimFileIndex` (4c5740, from ModelInfo.cpp), `CClumpModelInfo::GetBoundingBox` (4c5710, from ModelInfo.cpp), `CClumpModelInfo::GetModelType` (4c5720, from ModelInfo.cpp), `CClumpModelInfo::GetRwModelType` (4c5730, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #91, as before.
