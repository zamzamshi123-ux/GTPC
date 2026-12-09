# 2026-11-09: Game/Core/Pad.cpp copies other files emit (#38)

**Done:** 4 functions of #38 are inline copies that Frontend.cpp already emits, and each matches its copy byte for byte,
so they're recorded there with no new source: `CPad::DPadRightJustDown` (4410e0), `DPadUpJustDown` (53ee60),
`DPadDownJustDown` (53eea0) and `DPadLeftJustDown` (53eee0).

**Learned:** their labels (`CPad__DPadUpJustDown`) aren't read by `c++filt`, which is why earlier scans missed them
(docs/symptoms, `labels-c-plus-plus-filt-cant-read`, in #1326).

**Left:** the rest of #38, as before.
