# gc6: GetTextureCorners (#184)

**Done:** `GetTextureCorners` (584d90) matches. The draft multiplied once (`tx = (x - 6) * 500`) and added 500 for the far
corners, and cl then converted ty through the y argument's slot where the original puts every conversion through x's.
Android's shape, `tx` and `ty` as tile numbers and `(tx + 1) * 500` for the far corners, gives the original's code
once its `- 3000` is folded into them (`tx = x - 6; ty = 5 - y;`). Android's own constants (`11 - y`, `* 500 - 3000`)
are 0x77 bytes against 0x70. Several other shapes didn't match: the arguments reused, casts, the products in locals,
`CVector2D` constructors, chained stores, no locals at all.

**Learned:** where a draft has simplified Android's arithmetic, try Android's expression shape again with the PC's
constants before anything else: here the multiplications per corner were what set the conversion slots.
