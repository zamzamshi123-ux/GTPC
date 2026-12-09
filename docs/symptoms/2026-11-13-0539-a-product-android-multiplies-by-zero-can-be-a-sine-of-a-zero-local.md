# A product Android multiplies by 0.0f can be the sine of a local that's always zero

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: game

**Symptom:** Android's source has `x - x * fPulseFrac * 0.0f` and a local commented as unused, its DWARF location a
constant 0 for the whole function (`fSizeMult` in `C3dMarkers::PlaceMarker`, 725120). The original doesn't fold the
product away: it loads a double 0.0 (`fld qword ptr [859ef8h]`), takes its sine with `fsin`, and multiplies
(`fmul st(1); fmul [fPulseFrac]; fsubr st(1)`).

**Try:** `CMaths::Sin(fSizeMult)` for the zero: cl 13 propagates the local's 0.0f into the call and still works the
sine out at run time, where Android's compiler folded sin(0) to 0 and left the local with nothing using it.
`pMarker->m_fSize = pMarker->m_fStdSize - pMarker->m_fStdSize * fPulseFrac * CMaths::Sin(fSizeMult);` matches (a
literal `CMaths::Sin(0.0f)` gives the same bytes, so the local is the DWARF's evidence, not the binary's). The other
float forms the same function wanted: `fSize - fSize * 0.3f * (25.0f - fCamRange) / (25.0f - 5.0f)` for the size near
the camera, where Android's `fSize + ... / (5.0f - 25.0f)` multiplies by the constant before fSize (the original
multiplies by fSize first, then by 0.015f), and `DEGTORAD(...)` with its brackets round the three sines' angles and
round `CTimer::GetTimeStep() * pMarker->m_nRotateRate` in RotateZ's, which is what orders `fsin` after the `test ah, 5`
of the roof test and the two `fmul`s among the matrix position's copies.
