# VC6: a callee expanded many times, and the form of its return decides where its own callee stops being expanded

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under RenderWare's VC6 a function expands a small callee at every one of its calls, as the original does,
but the callee's own callee is expanded in one copy fewer, or one more, than in the original. Seen in
`RpGeometryStreamRead` (74d190): it expands `RpGeometryDestroy` at its twelve failures, and the original has
`GeometryAnnihilate` expanded inside the first nine and called from the last three, where ours had eight and four
(54 instructions off).

**Seen**, in the logging VC6's `caller` lines (docs/decompiling.md#vc6s-inliner): `RpGeometryStreamRead` is 924, so its
budget is 1848. Each `RpGeometryDestroy` takes its own size, and the calls in its copy are then looked at with what's
left divided by the failures still to come, this one included; an expanded `GeometryAnnihilate` (99) comes off the
caller's budget too. So the ninth copy needs (budget - size) / 4 to be 99 or more, and the tenth (budget - size) / 3
to be under 99.

`RpGeometryDestroy`'s own code is the same in all of these forms, and its size isn't:

| Form | Size | `GeometryAnnihilate` in the twelve copies |
|---|---|---|
| `RwBool result = TRUE; ... result = GeometryAnnihilate(geometry); ... return result;` | 80 | expanded in 8, called from 4 |
| `GeometryAnnihilate(geometry);` in the arm, `return TRUE;` once at the end | 73 | expanded in 9, called from 3: the original's |
| `return GeometryAnnihilate(geometry);` in the arm, `return TRUE;` after it | 70 | 9, then 2 called, then the last expanded |
| the same without the inner `if`'s braces | 68 | 9, 1 called, 1 expanded, 1 called |

With the second form `RpGeometryStreamRead` matched, and `RpGeometryDestroy` (74ccc0) still did.

**Try:** when the inlining differs one level down, read the nested `caller` lines' `budget=` and `left=`: the budget
there is the outer one divided by `left`. Then try the natural forms of the middle function and take their sizes from
its `inline` line.
