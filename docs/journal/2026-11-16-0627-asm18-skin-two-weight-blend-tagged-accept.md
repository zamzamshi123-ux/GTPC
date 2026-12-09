# 2026-11-16: _rpD3D9SkinGenericMatrixBlend2Weights accepted with FAKEMATCH tags (asm18)

**Done.** 7ca410 `_rpD3D9SkinGenericMatrixBlend2Weights` matches rpskin.lib's skind3d9generic.obj (= the exe), from
asm6's 67-byte form. Each of its 18 sums is written out with its own brackets and volatile reads (FAKEMATCH #2799);
the flow and integer code are asm6's draft, unchanged. That leaves none of the four skin blends as drafts.

**Learned** (symptom 2026-11-16-0627): the arm-1 point y step was early because of a paren node in the first product;
a bracketed term written third is still summed first by VC6 but issues its paren later. After that a chain search,
line by line in issue order, keeping every class of compiled bytes that agrees past the line, with 12 product shapes
(double brackets included) and one volatile operand, reached an exact form in eight steps; four lines needed double
brackets.

**Checked:** of the other drafts asked for, 75f0b0 (`_rpD3D9GenerateVertexShader`) and 81f360 (the DDS reader) have SDK
objects of another revision (7276 and 6625 bytes against the exe's 7232 and 5808), so they can't be byte-exact against
them; the other eight (754e20, 7578c0, 759790, 75e5e0, 763310, 7c90d0, 7c9680, 8149e0) have SDK objects identical to
the exe, relocations masked.
