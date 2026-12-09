# 2026-11-09: Game/Peds/PedGroup.cpp copies other files emit (#56)

**Done:** 4 functions of #56 (Game/Peds/PedGroup.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CTaskSimpleNone::CTaskSimpleNone` (463540, from script.cpp), `CTaskSimpleNone::~CTaskSimpleNone` (463560, from script.cpp), `CTaskSimpleNone::Clone` (463570, from script.cpp), `CTaskSimpleNone::GetTaskType` (4635c0, from script.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #56, as before.
