# 2026-11-09: MatchAllModelStrings (#206)

**Done:** `MatchAllModelStrings` (5b57c0, `FileLoader_overlay.cpp`) matches: Android's 169 lookups less the eight
`veg_palm*` ones and `sw_gas01`, 160 in the same order. Each index is named as `ModelIndices.h` already has it, or
after the binary's label (`miBarBarrier10`, `miBomb`, ...) with Android's name in a comment, as that header does; five
were added there.

**Left:** `sub_5a2e60` in #206, as before.
