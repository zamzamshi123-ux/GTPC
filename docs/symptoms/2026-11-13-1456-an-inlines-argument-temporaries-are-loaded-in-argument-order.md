# An inline's argument temporaries are loaded in argument order

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** an expression of several calls to a float inline (`CMaths::Sqr(a) - CMaths::Sqr(b) - CMaths::Sqr(c)`)
loads the arguments in the order they're written, and the original loads one of them later: ProcessDiscCollision
(413960) loads the radius first where the original loads the y and x differences first, then the radius. Two float
locals for the differences, set ahead of the expression, made it match (FAKEMATCH #957).

**Try:** each call's argument becomes a temporary assigned ahead of the expression, in argument order, and the x87
allocator takes them in that order (`x87 node ... $T30305 order=113`, `$T30309 order=111`, `$T30313 order=109`: the
first assigned has the highest order and is loaded first). An operand written as plain arithmetic (`r * r`) isn't such a
temporary: its load is a common-subexpression temporary made in the expression, after the arguments'. So
`disk.m_fRadius * disk.m_fRadius - CMaths::Sqr(dy) - CMaths::Sqr(dx)` loads dy, dx, then the radius, and matches with
Android's Sqr calls for the differences.
