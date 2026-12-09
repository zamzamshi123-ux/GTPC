# Brackets earlier in a function renumber C2's temporaries

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a sum or product loads a variable first where the original loads a value cl computed once and kept in a
temporary (a common subexpression, `tv<n>` in the listing), or the other way round, and no form of the statement itself
changes it. The `commute` line shows the variable against `tv<n>`: a temporary's rank is its number times 64, 16 bits of
it, so from `tv1024` on it wraps and ranks against a variable's number times 32.

**Try:** brackets in an EARLIER statement, not the one that differs. Each bracketed sub-expression is a `paren` node
that C2 gives a temporary of its own, so every later temporary's number goes up by one per pair, while the variables'
numbers stay where they are. Work out from the log how many it needs and look for that many natural brackets before the
line, round arithmetic (not round a lone call). `FxEmitterBP_c::RenderHeatHaze` (4a1940): the triangles' shared
`bottom.x + right.x` was `tv1036` (`0300`) against `prtPos.x`'s `$29` (`03a0`), so cl added prtPos.x's way round where
the original loads the temporary first; Android's size update `size.x = size.x + ((rand / 255.0f) - 0.5f) * bias.x`
gives `tv1038`, and with brackets round its product in both lines `tv1040` (`0400`), and the function matches. Brackets
don't move the front end's temporaries (`$T<n>`, a by-reference argument of an inlined call) or a split local's members:
those are numbered elsewhere (CPlane::PreRender's DotProduct arguments and CRope::Update's RopeBaseSpeed kept theirs).
