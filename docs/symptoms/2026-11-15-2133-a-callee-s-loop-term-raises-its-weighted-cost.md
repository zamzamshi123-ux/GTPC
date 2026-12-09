# A callee's loop adds a share of its cost to `weighted`

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the logging compiler gives a callee with a loop a `weighted` far above what its `early` and `site freq=`
give by the formula in 2026-11-14-1116 (about twice `early` at a block of frequency 1, 2026-11-14-1201), and the
original inlines it where ours calls it, or the other way round.

**Why** (read in cl 13's C2, `inl_score_site` 10771671): `weighted` is worked out from `early + cost78 * b / 254`, not from
`early`. `b` is the callee record's byte +4Ah, set once per callee by `inl_build_record` (1072edf0) to
`254 * L / T + 1`, where `T` is the callee's tuple count and `L` the count of marked tuples in its largest top-level loop
(1071b5d4, capped by an option), so the term is about the share of the callee that sits in a loop, times its cost. A
callee without a loop has `b = 0` and is weighed at `early`. The term doesn't depend on the call site.

**Worked out:** `CMatrix::ScaleAll` has cost78 47, early 39 and a loop term of 37, so it's weighed at 76:
`(6 * 76 + 76 / f) / 7` below `f = 1` and `(2 * 76 + 76 / f) / 3` above it. Against `inlT=74` it inlines only at a block
hotter than about 1.09, which no case of a 20-entry switch in a `while` reaches (9.33 / 40 = 0.23, weighted 111). So
in `CReplay::PlayBackThisFrameInterpolation` (45f380), where the original inlines both calls and its other callers
(weighted 86, at hotter blocks) call 45af40, no natural source shape gives the original's verdicts; the draft uses a
forced-inline copy.

**Try:** when a callee with a loop inlines in the original where the frequency can't reach the needed weight, compare
with the callee's other sites in the original: if hotter sites call it, the inlined copy wasn't an ordinary call.
