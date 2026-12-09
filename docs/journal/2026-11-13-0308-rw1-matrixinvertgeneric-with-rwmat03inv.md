# 2026-11-13: rw1, MatrixInvertGeneric's 3x3 part through rwplcore.h's rwMat03Inv

**Done**
- `MatrixInvertGeneric` (7f2160, bamatrix.c, a draft) now has its 3x3 inverse as `rwMat03Inv`, the SDK header's macro
  (rwplcore.h), with dst's and src's rows in order. 13 instructions off before (the hand-expanded products, bracketed
  per product as an earlier search found them), 7 now, and the first 0x11a bytes match: every product, the
  determinant and the normalisation are the original's. All of bamatrix.c's matched functions still match, including
  `RwMatrixQueryRotate`, which needs this draft compiled ahead of it.
- What's left is the translation: pos.y's middle product loads its operands the other way round, and the original
  sums pos.z's terms y, x, z (pos.x's and pos.y's z, y, x on both sides). Every order and bracketing of each product
  in pos.y's and pos.z's lines (64 each) and Android's plain lines (20 off) were no better than the lines it has.

**Learned**
- The macro differs from the expanded text in two ways. It scales by `*=` and puts `normalize` on the right
  (`-det * normalize`), where Android's text and the old draft multiply by `normalize` from the left. It also wraps
  each factor in `rwMat01Det`'s brackets.
- The 2x2/3x3/4x4 determinant and inverse macros, `rwMat0nDet` and `rwMat0nInv`, are worth trying wherever a
  RenderWare draft works out a cofactor by hand.

**Next**
- The position's three lines. A temporary vector, or `RwV3dNegate` of one, didn't fit the original's three
  `fchs`, so wasn't tried.
