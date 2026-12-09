# 2026-11-09: Game/ModelInfo/AtomicModelInfo.cpp copies other files emit (#89)

**Done:** 9 functions of #89 (Game/ModelInfo/AtomicModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAtomicModelInfo::CAtomicModelInfo` (4c5540, from ModelInfo.cpp), `CDamageAtomicModelInfo::CDamageAtomicModelInfo` (4c55a0, from ModelInfo.cpp), `CAtomicModelInfo::~CAtomicModelInfo` (4c5590, from ModelInfo.cpp), `CBaseModelInfo::~CBaseModelInfo` (4c5510, from ModelInfo.cpp), `CDamageAtomicModelInfo::~CDamageAtomicModelInfo` (4c55d0, from ModelInfo.cpp), `CAtomicModelInfo::AsAtomicModelInfoPtr` (4c5560, from ModelInfo.cpp), `CDamageAtomicModelInfo::AsDamageAtomicModelInfoPtr` (4c55c0, from ModelInfo.cpp), `CAtomicModelInfo::GetModelType` (4c5570, from ModelInfo.cpp), `CAtomicModelInfo::GetRwModelType` (4c5580, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #89, as before.
