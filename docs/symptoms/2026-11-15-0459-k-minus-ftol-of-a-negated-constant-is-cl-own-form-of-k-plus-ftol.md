# `k - ftol(x * -c)` is how cl 13 compiles `(int)(x * c) + k`

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original converts a float product with a negated constant and subtracts the result from a small
constant: `fmul [-255.0]; call __ftol2; mov ecx, 40h; sub ecx, eax`, or `fmul [-2.0]; call __ftol2; mov ecx, 1; sub ecx,
eax`. A tag or a draft then writes that literally (`64 - (uint16)(x * -255.0f)`, `1 - (Int32)(Length / -3.2f)`), because
nothing in the text seems to give the negation.

**Try:** Android's `(T)(x * c) + k` (or `k + T(x * c)`, or the conversion and an increment as two statements), with the
constant's sign as Android has it. cl 13 negates the constant and turns the add into a subtraction from `k` itself, so
these give the original's bytes. Seen in `CPlantMgr::UpdateAmbientColor` (5db310, FAKEMATCH #878, Android's
`(uint16)(c * 255.0f) + 64`), `CVehicle::AddWaterSplashParticles` (6ddf60, FAKEMATCH #1163: a splash count of
`1 + int32(Rain * 2.0f)`) and `CEscalator::AddThisOne` (fluff.cpp, Android's `(Int32)(Length / 3.2f) + 1`). The
`+ k` has to be folded into the converted value before the use: a loop bound written `j <= n` or `j < n + 1` keeps
`fadd st, st` and `lea ebp, [eax + 1]`. Camera.cpp's `25 - (int32)(blur_delta * -255.0f)` (12910) has the same shape.
