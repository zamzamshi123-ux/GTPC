# A `do ... while (0)` round a call site multiplies its inline frequency by ten

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the original inlines a callee at one cold site (deep in a switch case and an `else if`) that cl 13 calls,
with every other site of the same callee matching (so `__forceinline` breaks them), and the logging compiler's
`weighted` there is far over `inlT` only because of the site's low frequency.

**Try:** wrap the site's statements in `do { ... } while (0);`. C2's estimator counts it as a loop (body ten times what
enters it, 2026-11-14-1115) though no code is left of it, so each wrapper multiplies the site's frequency by ten. In
`CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0) CEventAcquaintancePedHateBadlyLit's constructor is at
0.021 (early 50, weighted 385 against 74) and needs over 0.229: one wrapper (0.21) still calls it (0x280 bytes against
0x2d0), two nested give 2.1, the constructor is inlined and the function matches. It's invented text, so it's a
FAKEMATCH (#2672).
