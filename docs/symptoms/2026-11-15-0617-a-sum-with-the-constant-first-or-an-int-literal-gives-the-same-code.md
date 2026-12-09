# A sum with the constant first, or an int literal in float arithmetic, gives the same code; the columns tell them apart

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a matched float statement whose operations libGTASA's line table puts in another order than our text, where
the leftmost operator is a `+` or `-` of a constant (`CPlane::ProcessControlInputs`' gear angle: the add at column 26,
the multiply at 51; `CMirrors::BuildCameraMatrixForScreens`: the add at 48, the multiply at 56), or where the gap
between an expression's start (its conversion row) and its first operator is shorter than our literal
(`CBrightLights::Render`'s alpha: 13 to 17; `CPlayerPed::ProcessControl`'s water cover: 48 to 52;
`CTaskSimpleCarOpenDoorFromOutside::ProcessPed`: `*` at 40, `-` at 45, `/` at 57).

**Try:** write the constant first and the literal as the gap gives it. cl 13 compiles `-1.0f + t * k` exactly as
`t * k - 1.0f`, `-1249.3f + Slide * 6.0f` as `Slide * 6.0f - 1249.3f`, `1057.3f + Slide * 3.0f` as the other order, and
`255 * (...)`, `100 * (...)`, `m * (1 - a / b)` as their float-literal forms (whole files match either way): so the
original's `255 *` (a 4-column gap) and `1 -` (`*` to `-` is 5) can be written as they were. A product with a call or
an int-to-float conversion is free the same way (`0.1f * g_surfaceInfos.GetRoughness(...)`, `HALFPI *
m_nSuspensionHydraulics / ...`, `aTraces[i].Opaqueness * invLifeRatio`). A product of two leaves is not
(`CPed::CalculateNewVelocity`'s two products swap without a byte changing, but the first `*` already sits at the original's
column, so the text keeps its order): check every swap by its columns, not only by which instruction pairs with which.
helpers/fixup2/opord.py lists statements whose arithmetic (and, opord2.py, calls and conversions) run in another
column order than libGTASA's, wrapped statements included.
