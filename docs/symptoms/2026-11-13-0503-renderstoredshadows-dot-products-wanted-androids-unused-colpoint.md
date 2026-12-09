# RenderStoredShadows' dot products wanted Android's unused CColPoint

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: locals

**Symptom:** every inlined `DotProduct` of a long function multiplies its x term first where the original multiplies y,
then x, then z, and 2 to 15 dead `int` locals at the top give the original's order (16 to 33 don't).
`CShadows::RenderStoredShadows` (70a960), in a part of the function Android doesn't have (the shadows drawn on the
water).

**Try:** before keeping a pad, diff the draft's declarations against Android's for the whole function, not only the
part being worked on: Android declares `CColPoint TestColPoint;` at the top and never uses it, the draft had dropped it,
and with it back the terms come out in the original's order with no pad (1121 to 786 bytes, the rest being the
scheduler's region breaks). This is `2026-11-13-0207-an-unused-locals-hit-is-often-an-android-local-the-pc-draft-dropped`
once more; what's new is that the local is a class with no constructor, which leaves no trace in the frame, and that
one such local stood for a window of fourteen counts. Brackets move the same count: three of the bracket placements
tried in the water vertex's U and V turned the terms round again.
