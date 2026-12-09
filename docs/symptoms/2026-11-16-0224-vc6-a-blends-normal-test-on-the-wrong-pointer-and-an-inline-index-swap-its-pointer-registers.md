# VC6: a skin blend's normal test on the wrong pointer, or an index read inline, swaps its pointer registers

Family: locals

**Symptom:** in one of the skin plugin's generic blends (skind3d9generic.c, VC6) two of the pointer parameters
(vertices, normals, originalNormals) are in each other's registers or stack slots, and no float form changes it, as
the integer allocation doesn't depend on the float code. The colour log shows the two ranges' `prio` the wrong way
round.

**Try:**
- **Which pointer a `NULL` test reads.** Look at the register each `test reg, reg; je` over a normal's block tests. In
  `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410) and `_rpD3D9SkinGenericMatrixBlend` (7c9da0) the weighted arm's
  tests read originalNormals (its register is the one the products read through), and only the one-bone arm and the
  last store test normals. With every test on normals, normals had the references and took vertices' register (and
  the general blend kept two more bytes of code); with the weighted arm's tests on originalNormals (as Android's
  x86matbl.cpp tests `if (originalNormals)`) the integer code is the SDK object's, 2Weights 439 -> 185 bytes off and
  the general blend 578 -> 224 before any float form was searched. The general blend also wants Android's
  `const RwMatrixWeights *matrixWeights = &matrixWeightsMap[i];`, not a stepped matrixWeightsMap: VC6 then keeps a
  pointer to w2 (`lea edi, [eax+8]`) and compares `[edi-8]`, `[edi]`, `[edi+4]` in memory, as the SDK object does.
- **A local for the index.** `_rpD3D9SkinGenericMatrixBlend1Weight` (7ca240) had vertices in esi and originalNormals in
  edx where the SDK object has them the other way round. The log: vertices prio 164 (22 x 8 in the loop's main block,
  less 10 and 2 for the blocks it lives through), originalNormals 176 (10 x 20 in the normal block, less 22 and 2).
  `const RwUInt32 matrixIndices = *matrixIndexMap++;` ahead of the matrix's address, the general blend's own local,
  gives vertices the higher priority and the SDK's registers; `&matrixArray[*matrixIndexMap & 0xff]` with the step
  apart, `*matrixIndexMap++` inline, `matrixArray + ...`, a `(RwUInt8)` index, `% 256`, a byte-offset form and 5800
  other statement-order combinations all left it at 164 against 176.

Float term and operand order in these functions follow VC6's address-temporary ranks, not the source; brackets
renumber them. Every bracketing, operand order and term order of each sum compiled in one file
([11-13-1458](2026-11-13-1458-thousands-of-forms-of-a-leaf-function-in-one-vc6-compile-compared-by-bytes.md)), line by
line with the prefix that agrees with the original as the measure, matched Blend1Matrix and (with one volatile read)
Blend1Weight; both are FAKEMATCH #2715. Where the original hoists one sum above a test into both arms (2Weights and
the general blend start both arms with matrix0's point x sum), the two arms' texts of that sum have to be searched as
one: changed apart, the hoist stops.
