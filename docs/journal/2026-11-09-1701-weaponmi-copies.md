# 2026-11-09: Game/ModelInfo/WeaponModelInfo.cpp copies other files emit (#93)

**Done:** 3 functions of #93 (Game/ModelInfo/WeaponModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CWeaponModelInfo::CWeaponModelInfo` (4c5760, from ModelInfo.cpp), `CWeaponModelInfo::~CWeaponModelInfo` (4c5790, from ModelInfo.cpp), `CWeaponModelInfo::GetModelType` (4c5780, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #93, as before.
