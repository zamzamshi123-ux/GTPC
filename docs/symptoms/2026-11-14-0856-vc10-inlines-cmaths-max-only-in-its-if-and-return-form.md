# VC10 calls CMaths::Max out of line in a big function where Steam inlines it, unless Max is an if and two returns

Folded into docs/decompiling.md#dual-matches on 2026-11-14.

Family: calls

**Symptom:** a rewritten draft whose VC10 build (`tools/dual.py --nonmatching --diff`) has `sub esp, 8; fstp [esp + 4];
...; fstp [esp]; call` at a `CMaths::Max` (or Min) where Steam's has the compare inline (`fld const; fld x; fcom st(1);
fnstsw ax; test ah, 41h; jne`). `CRope::Update` (557530, Steam's 56da80): the ped branch's `m_fWinchHeight =
CMaths::Max(m_fWinchHeight, 0.01f);`, while the vehicle branch's, earlier in the function, is inlined.

**Try:** it's Maths.h's ternary. With Min and Max written as `if (v1 < v2) return v1; return v2;` (the original's shape,
2026-11-14-0755), VC10 inlines that Max too, and 557530 goes from 62 to 33 instructions off Steam with stack offsets
masked; cl 13 is unchanged (58 bytes). The same header form takes 604500 from 262 to 253 and leaves 6513a0, 457410,
45f380, 614720, 612f90 and 68dc60 where they were. So for VC10 comparisons, a Max or Min call left out of line is the
header, not the caller.
