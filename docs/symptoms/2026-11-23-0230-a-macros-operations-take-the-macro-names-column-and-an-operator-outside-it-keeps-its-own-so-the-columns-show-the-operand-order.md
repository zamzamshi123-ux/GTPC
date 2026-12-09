# A macro's operations take the macro name's column and an operator outside it keeps its own, so the columns show the operand order

Family: order

**Symptom:** a line combines a macro with another operation, such as `0.5f * DEGTORAD(fov)`. libGTASA's code has the
operands the other way round, because InstCombine moved the constant to the right. You can't tell whether the original
wrote the half on the left or the right. Or every multiply on the line seems to share one column, so you can't tell
which one is the macro's.

**Try:** read the columns one operation at a time. Every operation that a macro expands to gets the macro name's column
([11-15-0912](2026-11-15-0912-sector-conversions-and-angle-conversions-are-macros-in-the-columns.md)). An operator
written outside the macro keeps its own operator's column. So the outside operator's column, left or right of the macro,
gives the operand order that the instruction order hides. deg (#3869) landed it in `CCamera::AvoidTheGeometry` (514030).
libGTASA's row 8873 has the `vmul` by PI (3d57aa) and the `vdiv` by 180 (3d57b2) at column 35, and the multiply by 0.5
(3d57b6) at 34, one column left, where the `*` just left of the macro is. deg checked each form with an r15c splice:

| Form | Columns (half, macro) |
|-|-|
| `0.5f*DEGTORAD(fFOV)` | 37, 38 |
| `0.5f * DEGTORAD(fFOV)` | 38, 40 |
| `DEGTORAD(fFOV) * 0.5f` | 48, 33 |

Only the half on the left puts its multiply left of the macro's, so the half comes first. The one-column gap is the
original's tight `*`, but ours keeps the file's spaced style. The landed line is `float fTanFOV = CMaths::Tan(0.5f *
DEGTORAD(fFOV));` (Camera.cpp:6988), with the same bytes. `Process_FollowPedWithMouse` (50f970) has the same pair at
rows 5804 [34 35] and 5831 [48 49] (Camera.cpp:7685, 7712).

`CPed::PreRenderAfterTest` (5e65a0) is the other case. Its row 7154:23 has the time-step multiply, the ×180 and the /PI
all at one column, so the product is inside the macro, `RADTODEG(CTimer::GetTimeStep() * m_fGunSpinSpeed)`, and not a
product outside it. A whole lerp at one column is a macro of its own, such as Camera.cpp's sine-ease sites, which match
`UNK_MACRO_51B850`'s family (Camera.cpp:136), not DEGTORAD
([11-16-0431](2026-11-16-0431-a-lerp-whose-operators-share-one-column-is-a-macro-whose-brackets-a-tag-stood-for.md)).
deg's kit (`~/.cache/gtasa-pc/fm/deg/kit/`: `an.py` for the rows of each site's PI and 180 operations, `var.py` with
`specs/tan.py` for the splice) and its table are in `~/.cache/gtasa-pc/fm/deg-result.txt`.
