# A RenderWare matrix inverse is rwplcore.h's rwMat03Inv

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a RenderWare function computes a 3x3 inverse by cofactors (`up.y * at.z - up.z * at.y` and so on, a
determinant tested as `determinant.nInt != 0` and a `normalize`). Under VC6 the original loads the other operand first
in some of the products, and no per-product order or bracketing gets all of them. Seen in `MatrixInvertGeneric`
(7f2160, bamatrix.c). It was 13 instructions off with the best per-product brackets, and 45 written as Android has it.

**Try:** `rwMat03Inv(r..., m...)` from rwplcore.h, with the destination's and the source's rows in order
(`dst->right.x, dst->right.y, dst->right.z, dst->up.x, ..., src->right.x, ..., src->at.z`). Every product, the
determinant and the normalisation came out as the original's (13 to 7, the rest being the translation's lines). The
macro scales by `*=` and puts `normalize` on the right of each cofactor (`-rwMat02Det(...) * normalize`), and wraps each
factor in `rwMat01Det`'s brackets, which the expanded text doesn't. `rwMat02Inv`, `rwMat04Inv` and the `rwMat0nDet`
macros are there too.
