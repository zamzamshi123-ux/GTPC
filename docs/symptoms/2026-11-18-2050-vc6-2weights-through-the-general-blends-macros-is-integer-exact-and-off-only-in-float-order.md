# VC6: the two-weight skin blend written with the general blend's macros is integer-exact, and off only in float order

Family: floats

**Symptom:** `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410, FAKEMATCH #2799) matches only with about 40 bracket
pairs and 9 volatile reads written into its 18 sums. With the sums bare, as Android's x86matbl.cpp writes them, it is
185 bytes off from +49, all of them in float operand and term order. The bytes compared are the exe's, which are
rpskin.lib's `skind3d9generic.obj`.

**Try:** write it the way `_rpD3D9SkinGenericMatrixBlend` (7c9da0) is written in the same file. Use that function's
sum macros: `D3D9SKINBLENDPOINT`/`NORMAL` in the one-bone arm, `D3D9SKINWEIGHTPOINT`/`NORMAL` with `=` for matrix0, and
`(D3D9SKINPOINTX(originalVertices, matrix1)) * matrixWeights->w1 + vertex.x` for matrix1. Read the weights through
`const RwMatrixWeights *matrixWeights = &matrixWeightsMap[i];` with a plain `i++` loop, as that function and Android
do. Every integer instruction is then the object's, and so are the one-bone arm's three point sums (123 bytes off, the
first at +c2, at the one-bone normal x). Other results, each from `try-func.py --diff` (bytes off):

| form | off |
|---|---|
| sums bare, `matrixWeightsMap++` loop (the draft's) | 185 |
| the file's macros, `matrixWeightsMap++` loop | 162 |
| sums bare, `matrixWeights = &matrixWeightsMap[i]` | 150 (one `mov` moves) |
| macros and `matrixWeights` | **123** |
| the same with `matrixWeights` declared before `matrixIndices` or after `matrix1` | 123 |
| the same with `matrix1` declared in the weighted arm | 646 (frame) |
| one `matrix` reassigned for the second bone (bare or macros) | 605 / 604 (frame) |
| the general blend's `+=` into `vertex` and `*(RwV3d *)vertices = vertex` | 589 (frame) |
| `const RwReal w0 = ..., w1 = ...` locals | 622 (frame) |
| macros and `matrixWeights`, with 1, 2 or 3 pairs round the one-bone point z | 123 / 137 / 118 |
| the tagged body, with only the `matrixWeights` change | differs (its brackets fit the old numbering) |

In the 123-byte form, VC6's commute log (`tools/logging-cl.py --vc6`) has every remaining product as two `[tv<n>+0]`
reads, ordered by `n` mod 4 as [11-13-1501](2026-11-13-1501-vc6-bracket-pairs-renumber-address-temporaries-mod-4.md)
says. The lines still off start at the normals. Those are the lines where the general blend needed volatile reads too
(#2762: no bracket form there loads originalNormals' operand first). So the original may well have used one set of
macros for both functions. If #2762's macros are ever replaced by a natural text, try that text here first, with
`matrixWeights`. **Unconfirmed**: no form tried here matches.
