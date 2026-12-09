# A body libGTASA has twice (line 0) can be a single body on PC

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** libGTASA's line table gives a whole block no rows (every instruction at line 0, W2: clang merged two
copies), so mobile's source wrote it twice, while our draft writes it once (`if (!b || c) { body }`). Rewriting the
draft with the two copies (Android's `if (b) { if (c) { body } } else { b = true; body }`) makes cl 13 emit both
copies: `CAutomobile::PlaceOnRoadProperly` (6af420) goes from 0x4f0 bytes (the original's size) to 0x57b.

**Try:** a line-0 block in libGTASA says what mobile's text was, not PC's. Check the PC function's size against one
copy before following it: cl 13 keeps duplicated bodies apart where clang merges them, so if the PC code has one
copy, the PC source has one (here the `||`). Found with helpers/gcols/zero.py, which lists line-0 instruction counts
ours vs libGTASA per draft.
