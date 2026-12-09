# A callee with a loop is weighed at about twice its `early`

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** an inline callee's `weighted` at a call in the caller's first block, where the block frequency is 1 and
`weighted` should be the callee's `c` (2026-11-14-1116), is far above its `early`, and the frequency worked out from
`early` and `weighted` comes out colder than any block the call can be in.

**Try:** look for a loop in the callee. With one, `weighted` is worked out from a cost about twice `early`, whatever the
loop's form; without one it's `early` itself. Measured at a caller's first block (`void c(int s) { L(s); }`), cl 13 /O2:

| Callee | cost78 | early | weighted |
|---|---|---|---|
| four `g[i] *= s;` written out | 65 | 52 | 52 |
| `if (s > 3) g[0] *= s; g[1] = h(s);` | 39 | 36 | 36 |
| `for (i = 0; i < 12; i++) g[i] *= s;` (as `while` or `do`: the same) | 34 | 31 | 59 |
| the same with a bound `n` | 40 | 35 | 61 |
| the same with a call in the body | 36 | 33 | 64 |
| two nested `for`s of 4 | 61 | 58 | 115 |
| CMatrix::ScaleAll (four rows, three products each in an inner `for`) | 47 | 39 | 76 |
| ScaleAll's rows as `i += 4` / with each row's three products written out | 47 / 121 | 39 / 103 | 76 / 103 |

Under one `if` the loop callee's 31 scores 67, which is 8/7 of 59, so the frequency rule applies to the doubled cost,
not to `early`. A callee whose loop the optimiser unrolls whole (a constant count of 4 with a body written out) has no
loop left and is weighed at its larger `early`. So a loop callee needs a block about twice as hot as a straight-line one
of the same `early` to inline: `CReplay::PlayBackThisFrameInterpolation` (45f380) can't inline ScaleAll at any case of
its packet switch (weighted 111 at 0.24 of the top, where `GetSlot`, early 26, is at 38), and inlining it there would
need a block hotter than the function's top. What C2 doubles isn't read yet (unconfirmed: the callee's own loop
frequency in the cost); the numbers above are the logging compiler's.
