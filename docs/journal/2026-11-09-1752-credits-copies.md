# 2026-11-09: Game/Core/LoadMonitor.cpp copies other files emit (#159)

**Done:** 1 functions of #159 (Game/Core/LoadMonitor.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CCredits::Render` (53d5b0, from Main.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #159, as before.
