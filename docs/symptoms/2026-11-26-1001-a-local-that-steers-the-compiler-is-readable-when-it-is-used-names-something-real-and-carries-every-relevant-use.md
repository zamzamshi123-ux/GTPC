# A local that steers the compiler is readable when it is used, names something real, and carries every relevant use

Family: locals

**Symptom:** a cleanup replaces a tagged workaround (volatile reads, labels, a copied test) with a new local, and the
bytes need that local. Now someone has to decide whether the local is an untagged readable form or a pad. Under
CONTRIBUTING's "Readable is enough", an extra local is plain code, but "dead code ... that exist[s] only to steer
the compiler" stays tagged. Count pads of unused or used-once locals are still pads
([11-24-0813](2026-11-24-0813-a-used-local-payment-is-still-a-pad-when-its-locals-are-there-only-to-be-counted-used-once-unknown-to-the-dwarf-and-noted-as-the-mechanism.md)).

**Try:** the three audits this round (aud73, aud76, aud79) used the same test. The local is readable, and needs no
tag, when:

1. **it is used.** It is read as well as written, with no dead store and no use only for the count.
2. **it names something real:** a value the code has anyway, with a type and name a reader would pick.
3. **every relevant use goes through it.** Uses don't flip between the local and the original arbitrarily. An
   asymmetry is fine where the bytes force it and the comment says so.

Precedents:

- **#4172's `dst`** (d3d9vertexdeclaration.c:122 onwards). Each of InstWeights' 15 cases declares
  `RwUInt8 *dst = mem;` at its block's top and walks it. That is one walking pointer per case, uniform over every
  case, with no counted subset. libGTASA's RW DWARF has the same style: `_rwRasterSetFromImage8888` declares
  `palette` in its case block, beside function-level x and y. aud73 accepted it. The sibling Inst functions keep a
  function-level dst, a style difference the ruling allows.
- **#4178's `inNormal`** (skind3d9generic.c:263). `const RwV3d *inNormal = originalNormals;` names this vertex's
  input normal and carries all 27 normal reads in the nine normal sums. aud76 measured why it can't go further:
  an `inVertex` as well is 32 lines off, testing `if (inNormal)` is 4, and declaring it first in the loop is 4.
  Without it, the function is 8 lines off.
- **#4183's `h`** (d3d9dxttex.c:1287). `h = levelHeight;` is the height half of the `w`/`h` pair, and every
  compressed-height use goes through it (`>>= 2`, the zero clamp, the `h * w` product). levelHeight no longer
  changes meaning halfway through the block. Without `h`, 81f360 differs (aud79).
- **Support only: libGTASA's RW DWARF has the same kind of pointer and size copies.** These are inCur (five times),
  cpInCur, srcLinePixels and linePixels (imrascnv, palquant), and curWidth/curHeight in xboxtex.cpp's
  `_rwOpenGLNativeTextureReadXBOX`, paired copies of the raster's size halved per mip. These are other RW sources,
  so they show the style, not the function's text.

A local that fails any of the three, such as one declared only to be counted, used once to pay a window, or
unknown to the DWARF where the DWARF lists the function's locals, is a pad and keeps its tag. A bracket left
inert after such a change, like `(matrix1->_23)` in Blend2Weights' matrix1 normal y (aud76), can go in the next
edit.
