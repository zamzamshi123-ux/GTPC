# VC6: a call the original keeps and the draft expands gives an interval for a function's size

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** a RenderWare draft under VC6 expands a static helper at one call more than the original
(`RpTriStripMeshTunnel`, 75b780: of `_rpTriStripTunnelEdges`' three calls in the inlined `_rpTriStripTunnelValid` the
original expands the first and calls the other two, the draft expands two). Reordering the calls only moves which one.

**Try:** work the budget out from the inliner's log (`tools/logging-cl.py --vc6 ... /d2Fgout.log`, the `caller` lines)
before changing anything, as it bounds the sizes from both sides. Each verdict is `size <= budget`, and the budgets
are sums of the sizes above it: here `(1000 - Find) / 2 - Valid` for Valid's calls, and
`1000 - Find - Valid - Edges - Complement` for the complement's. The original's verdicts (Edges expanded once in Valid
and once in the complement, `_rpTriStripPolygonNumStripEdges` called) then hold only for Edges at 86 to 117 (66 in the
draft), or Valid at 169 to 206 (130), or Find at 494 to 558 (455), each with the others as they are; an interval that
comes out empty rules that function out. Then look for a form of that size that compiles to the same bytes: the
toggle in Edges written as `if (strip) strip = FALSE; else strip = TRUE;` is 90 (a local for the edge makes it 62, `?:`
69, `== FALSE` 67), still matches Edges' own code (75bb20), and gave all five of the original's verdicts and 45
instructions fewer in the draft. A probe that only moves a size (three chained dead locals in Valid, 145) is worth a
run too: it showed a second verdict flip that the first analysis had missed. Which of the candidate functions really
was bigger the bytes don't say, so a form found this way is a FAKEMATCH unless something else shows it; here it was
left out and written in the draft's comment.
