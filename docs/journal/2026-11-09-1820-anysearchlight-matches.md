# 2026-11-09: CTheScripts::IsEntityWithinAnySearchLight matches (#70)

**Done:** the draft of `IsEntityWithinAnySearchLight` (493960, `sub_493960`) compares byte for byte once out of its
`#ifdef`, as it stands, and is accepted. Its comment (the position's loads and stores in another order) no longer held and
is gone.

**Left:** the rest of #70, as before.
