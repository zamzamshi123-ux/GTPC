# `fst` needs the reload right after the store

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** a float stored to a stack variable is read again by the next statement. The original writes `fst [m];
fmul [m]` (the value stays on the x87 stack and is used as one operand) where ours writes `fstp [m]; fld [m]; fmul [m]`,
or the other way round. The x87 log's verdicts are the same in both builds (the variable is `x87 memory`, so this isn't
the keep-or-spill rule of #2481), and the scheduler log already shows `fst` or `fstp; fld` as nodes, so the choice is
made before scheduling.

**Try:** move a neighbouring statement. cl turns a store followed by a load of the same location into `fst` only when
nothing comes between them in the code it lowers, and an integer statement in between, even one the scheduler later
moves away (`mov bl, 1`), is enough to keep them apart. In `CWaterLevel::RenderBoatWakes` (6ed9a0) Android's
`bRenderSegment = true;` sits between `vec2dDirB.y = ...;` and the length test that reads `vec2dDirB.y` first, which
gives `fstp; fld`; set at the top of the loop body (or anywhere ahead of the `.y` store) it gives the original's `fst`,
and the function matches. libGTASA's line table has no row for the store (clang folds the flag), so it can't place it.
