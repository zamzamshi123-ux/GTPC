# VC6: named float sums added in another order are the ones with a bracket or a macro in them

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare function (VC6) works out several float locals, each a sum of products, and adds them at the end
(`result = error_x + error_y + error_z + error_w;`). Every sum's own terms come in the original's order, but the sums
are added in another: the original x, w, z, y, ours w, z, x, y. The order they're written in the last statement, and
the order of the statements, change nothing. `_rwMatrixIdentityError` (7f1590, bamatrix.c), with Android's text:
`error_z = error_z * error_z + (mz->x * mz->x + mz->y * mz->y);` and `error_w = RwV3dDotProduct(mw, mw);`.

**Try:** read the last `commute` line of the final statement (the logging compiler, "VC6's operand order" in
decompiling.md). A named float local's value is a `paren` tree there and the four are sorted by rank, whose high word
grows with the tree's size: the macro's sum, with a bracket round every operand, product and partial sum, was `216`,
the sum with one bracketed pair `20d`, and the two flat ones `20b`, so the macro's came first and the bracketed one
second whatever their hashes. Writing all four flat (`error_w = mw->x * mw->x + mw->y * mw->y + mw->z * mw->z;`, z's
pair unbracketed) leaves them level at `20b`, ordered by the hashes of VC6's value temporaries, and gave the
original's x, w, z, y and every x87 instruction: 82 bytes off to 33. A sum the original adds first is then the one
with the most brackets in the source; with none anywhere the hashes decide.
