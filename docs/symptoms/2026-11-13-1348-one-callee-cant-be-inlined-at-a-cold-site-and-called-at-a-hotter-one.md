# One callee can't be inlined at a cold site and called at a hotter one

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original has a callee's body copied into one function, at its top level, and calls the same callee
out of line from another function's loop, and no form of the callee gives both. `D3D9RenderNotLit` (5da640): the
logging compiler scores it `early=77 weighted=77` at the end of `D3D9RenderPreLit` (inlT 74, so a call) and `early=77
weighted=57` in the render callback's loop (inlined), the other way round from the original.

**Try:** don't look for a callee form. `weighted = (early * 1e8 / frequency + 2 * early) / 3` only falls as a site gets
hotter, so with the callee's body in the file, a cost that inlines it at the cold site inlines it at the hot one too. The
original either wrote the body out at the cold site, or couldn't see the callee at the hot one (another file), with a
smaller `early` where it was inlined (#837).
