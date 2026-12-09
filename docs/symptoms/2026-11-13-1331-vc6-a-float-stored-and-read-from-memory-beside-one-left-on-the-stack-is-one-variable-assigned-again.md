# VC6: a float stored and read from memory, beside one left on the x87 stack until later, is one variable assigned again

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** a RenderWare draft under VC6 scales two vectors by two differences, each in a local of its own
(`dv2 = texCoords2.v - texCoords.v; RwV3dScale(&edge1, &edge1, dv2); dv1 = texCoords1.v - texCoords.v;
RwV3dScale(&edge2, &edge2, dv1);`). VC6 keeps the first on the stack and stores a copy (`fst [dv2]; fmul st(2)`), and
uses the second up in its last multiply (`fld st(1); fmul [edge2.y]` ... `fxch st(1); fmul [edge2.z]`). The original
stores the first and multiplies from memory three times (`fstp [esp+68h]; fxch st(1); fmul [esp+68h]` ...), and keeps
the second on the stack past its last multiply (`fld [edge2.y]; fmul st(2)`; `fld [edge2.z]; fmul st(2)`), popping it
only after the next statement (`fstp st(0)` twice). `CalculatePerturbedUVs` (8149e0). The second difference written
in the macro's argument matched once and stopped matching when an unrelated loop at the end of the function changed
its counter, so that form was luck.

**Try:** one variable for both, which was already assigned above and is assigned again below (here the reciprocal
length: `scale = _rwInvSqrt(...); ... scale = texCoords2.v - texCoords.v; RwV3dScale(&edge1, &edge1, scale);
scale = texCoords1.v - texCoords.v; RwV3dScale(&edge2, &edge2, scale); ... scale = _rwInvSqrt(...)`). Both halves
then come out as the original's. The variable that already held the reciprocal for the first difference, with a fresh
local for the second, gives the first half only; a local that is first assigned here and again much later (`dv`)
gives neither.
