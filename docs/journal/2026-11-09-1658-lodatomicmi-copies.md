# 2026-11-09: Game/ModelInfo/LodAtomicModelInfo.cpp copies other files emit (#92)

**Done:** 4 functions of #92 (Game/ModelInfo/LodAtomicModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CLodAtomicModelInfo::CLodAtomicModelInfo` (4c55e0, from ModelInfo.cpp), `CLodAtomicModelInfo::~CLodAtomicModelInfo` (4c5620, from ModelInfo.cpp), `CLodAtomicModelInfo::AsLodAtomicModelInfoPtr` (4c5610, from ModelInfo.cpp), `CLodAtomicModelInfo::GetModelType` (4c5600, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #92, as before.
