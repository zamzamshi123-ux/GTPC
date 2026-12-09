# A by-value parameter of a class with a destructor keeps a call out of line

Folded into docs/decompiling.md#the-logging-compiler on 2026-11-15.

Family: calls

**Symptom:** the original calls a small `static` helper of the same file that cl inlines, and the logging compiler
scores the call far under `inlT` (`early=17 weighted=38`). The helper's own copy matches, and it takes an argument in a
register (so it's `static` and was never inlined anywhere). Seen in `loadGrassModelSet` (`5dd220`, PC_PlantsMgr.cpp,
#228), which calls `setGeometryPreLitLum` (`5dd1e0`) with `CRGBA(255, 255, 255, 255)`.

**Try:** declare the parameter as the class with the destructor rather than its POD base: `CRGBA color` instead of
`RwRGBA color`. With `/GX` cl doesn't consider such a function for inlining at all (no `C2LOG` line for the call), and
the out-of-line copy's bytes don't change, only its decorated name (`...VCRGBA@@@Z`). A generated file shows the same:
`static int f(int *, D)` with `struct D : P { ~D() {} }` stays a call, the same body taking `P` or a `N : P` without
a destructor inlines; without `/GX` all three inline. Found by comparing per-target call counts between each draft and
the original (`/home/owner/.cache/gtasa-pc/helpers/callcmp.py`); the draft then differed only in a mask that kept
`rpGEOMETRYPRELIT` clear, which the original leaves set.
