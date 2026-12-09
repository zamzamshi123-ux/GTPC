# 2026-11-09: Game/Unknown copies other files emit (#1)

**Done:** 1 functions of #1 (Game/Unknown) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CModelInfo::GetModelInfo` (403da0, from AnimManager.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #1, as before.
