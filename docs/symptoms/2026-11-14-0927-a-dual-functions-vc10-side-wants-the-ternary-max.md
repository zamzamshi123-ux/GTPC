# A dual function's VC10 side matches Steam only with a ternary CMaths::Max

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: tools

**Symptom:** `CPathFind::FindNextNodeWandering` (451b70, dual) stays `equivalent` on cl 13's side with CMaths::Max as
the original's if/else, but its VC10 side differs from Steam's 4557c0 by 2 bytes: the loads of the subtraction's x and
y for `(CurrentCoors - ...).Magnitude() > CMaths::Max(7.0f, ...)` come the other way round.

**Try:** `dual.py` with Maths.h variants: it's dual with Max as a ternary, whether Min is a ternary or an if/else, in
or out of the class, and not with Max as an if (with or without `else`). `dual.py --mapped` with the ternary Max and
with the if/else gives the same result for every other mapped function: this is the only one that tells the two
apart. 1.0's line table has Max as an if (223:9, 224:3), so this is probably a Steam rebuild's header
(docs/symptoms/2026-11-14-0645-steam-shared-inlines-differ-from-1-0.md), and 451b70 belongs in `equivalent`. That needs
`try-func.py --equivalent` and `make-patch.py` on a build that matches, so it waits for the pads the header change
flips to be retuned (make-patch refuses while bytes outside the dual functions differ).
