# `push ecx` and `faddp` swapped ahead of a float argument: brackets round the product the faddp adds

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** one argument of a call, a sum of a product and a scaled constant, has its `faddp` after the `push ecx`
that makes room for it, where the original adds first: `mov eax, fTextWidth; push ecx; faddp` for `mov eax, fTextWidth;
faddp; push ecx`. `CHud::DrawHelpText` (58b6e0), 3 bytes, the bar chart's `(155.0f - textBoxYOffset) * 0.6f +
SCREEN_SCALE_Y(28.0f)` in the GREEN arm; the scheduler's log had `fmul 28.0` and the previous argument's `push eax` issued in one
cycle, so the `push ecx` was ready a cycle before the `faddp`
(docs/symptoms/2026-11-13-0922-the-scheduler-issues-two-nodes-a-cycle-and-never-two-x87-ones.md).

**Try:** which sub-expression gets the brackets matters, so try each one. Brackets round the product,
`((155.0f - textBoxYOffset) * 0.6f) + SCREEN_SCALE_Y(28.0f)`, gave the original's bytes, and so did a `(float)` cast there (both
arms written alike; the RED arm is the same either way). Round the whole sum or with the sum's or the product's terms
the other way round: no change (3 bytes). Round the difference: 6 to 9 bytes. Round `SCREEN_SCALE_Y(28.0f)`, whose macro has
its own: 19 to 36. A double `0.6`: 4 to 5. The pseudo-instruction has to be the one that's ready with the load of
the shared `screenHeight / 448.0f`, and only the product's is. The brackets are FAKEMATCH #1766.
