# A switch case's inline frequency, and reading what a verdict needs from `early`

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original inlines (or calls) a function at one site where cl does the other, and the question is
whether any form of the caller can move the weight far enough, or the callee's cost has to change.

**Try:** turn the logged pair into a frequency and a requirement before trying forms. With `weighted = (early / f +
2 * early) / 3` (2026-11-13-0801), `f = 1 / (3 * weighted / early - 2)` is the block's frequency against the
function's top, and a verdict the other way needs `f` over (to inline) or under (to call) `1 / (3 * 74 / early - 2)`.
If no place in the function has that frequency, it's the callee's `early` that differs, and under `inlS + 5 = 14` a
callee inlines whatever the weight. Measured in `CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0) with a
scratch copy of the constructor call (early 50) moved around its five-label `switch`: 1 at the top (weighted 50),
0.18 at a case's start (128), 0.09 under an `if` in the case (214), 0.047 in that `if`'s `else if` (385); with the
case as `default:` the `else if` is 0.29 (90). So a case of a five-label switch weighs under a fifth of the top and
`default` far more, and nothing in a case gets early 50 under 74: the original's constructor was scored under 14
there, and no form of ours is (48 to 51). In `CProjectileInfo::Update` (738b20) the same reading gives 0.52 for a call
the original keeps, against the 0.316 it needs, and each `if` level or early exit ahead of it is worth about 0.63
whatever it tests: `if (1)` in place of either enclosing test leaves the weight where it was, and so do the tests
joined by `&&`. Only the count of levels and exits moves it.
