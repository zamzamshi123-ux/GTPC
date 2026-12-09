# 2026-11-16: the skin plugin's one-bone generic blends accepted with FAKEMATCH tags (asm6)

**Done.** Of the 17 RenderWare drafts, the four skind3d9generic.c blends were claimed (#341); zsrv's rwnat held 80e270,
761170 and 816a80. Two now match rpskin.lib's object (= the exe):

- 7ca330 `_rpD3D9SkinGenericMatrixBlend1Matrix`: every sum written out with brackets found by compiling each line's
  bracketings, operand orders and term orders in one VC6 file and comparing bytes (FAKEMATCH #2715).
- 7ca240 `_rpD3D9SkinGenericMatrixBlend1Weight`: the matrix index in its own local (`matrixIndices`, the general
  blend's and Android's name) gives the SDK's registers; brackets as above and one volatile read (#2715).

**Learned** (symptom 2026-11-16-0224): the weighted arms of 2Weights and the general blend test originalNormals, not
normals (the register tested is the one the products read through; Android tests `originalNormals` too), and the
general blend wants Android's `matrixWeights = &matrixWeightsMap[i]`. With those the integer code is the SDK's and only
float order is left. A sum the original hoists into both arms has to be searched as one text.

**Still drafts:** 7c9da0 and 7ca410, being worked on (the general blend is exact in a search file with uniform per-line
texts and 30 volatile reads, being minimised). Not reached: the other eleven unclaimed RW drafts.
