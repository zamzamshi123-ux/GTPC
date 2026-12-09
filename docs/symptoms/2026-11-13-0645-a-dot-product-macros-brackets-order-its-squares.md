# RwV3dDotProduct's brackets order its terms: a sum of squares in another order may not be the macro

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** the squares of a vector held on the x87 stack are summed z, y, x in the original (`fld st(0) / fmul st(1)
/ fld st(2) / fmul st(3) / faddp / fld st(3) / fmul st(4) / faddp`), and y, x, z with the draft's
`RwV3dDotProduct(&vec, &vec)`, in every unrolled copy; 1 to 16 valued-local probes don't give the original's.
`InteriorGroup_c::SetupPaths` (595590), the last 30 bytes.

**Try:** the sum without the macro: `vec.x * vec.x + vec.y * vec.y + vec.z * vec.z` (written z, y, x it's the same
code). The SDK's `RwV3dDotProductMacro` brackets `(x*x + y*y) + z*z`, a `paren` that stops cl flattening the three
terms into one sorted list (docs/decompiling.md, operand order), so the first two are ordered apart from the third.
The original's expression had no such bracket. FAKEMATCH #2159, as Android's source has the macro.
