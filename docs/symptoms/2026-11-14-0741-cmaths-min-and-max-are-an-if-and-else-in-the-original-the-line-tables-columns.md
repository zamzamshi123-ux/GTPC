# CMaths::Min and Max are an if and else in the original: the line table's columns

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: calls

**Symptom:** `x = CMaths::Max(x, c)` (or `Min`) where the original keeps the result on the x87 stack and stores it once
after the arms join (`fcom; je L; fstp st(0); fld [c]; L: fstp [x]`), and cl gives a conditional store or a store in
each arm (`mov [x], imm`). Seen in `CPopCycle::UpdatePercentages` (610770), `COccluder::ProcessLineSegment` (71e130),
`CHeli::GenerateHeli` (6c6520), `CTimer::UpdateVariables` (5618d0) and `ComputeEntityBoundingBoxCornersUncached`
(5f1fa0); #2396 keeps float locals in the first three for it. Our Maths.h has `return v1 < v2 ? v1 : v2;`, Android's too.

**Try:** the original's DWARF says the body is `if (v1 < v2) return v1; else return v2;`. Min and Max are declared at
Maths.h:71-72 and defined out of the class at 213 and 221 (with Abs at 208, Clamp at 233, Eq at 244), with only `v1`
and `v2` and no local. The line table puts Min's code on 215 column 9 and 216 column 3 only (Max's on 223:9 and 224:3).
With tab indents, as Abs's `fabsf` call at 210:9 and Eq's `-` and `<` at 246:18 and 246:26 confirm, 215:9 is the `<`
of `\tif (v1 < v2)` and 216:3 is the `return` of `\t\treturn v1;`. A ternary's `<` would be at column 12 on one line.
Min's eight lines fit `if`, `return v1;`, `else`, `return v2;`, the brace and a blank line. Measured with
`try-func.py --all`, that body (in the class or out of it after the class) against the ternary:
- matches in Android's text: UpdatePercentages and ProcessLineSegment with no local (both #2396 locals go),
  GenerateHeli with only `t` left (`z` goes), and the `CTimer::UpdateVariables` draft. 5f1fa0's draft goes from 2265
  to 411 bytes. `CAutomobile::ProcessEntityCollision` (6ace70) matches with Android's
  `DotProduct(GetNormal(), GetUp())`, where ours has the operands the other way round.
- `CEntity::PreRender` (535fa0) and `CPopCycle::UpdateAreaDodgyness` (610560) then need Android's `MIN` macro
  where ours has `CMaths::Min`. The DWARF has no inlined Min at those lines, so the macro stays a ternary.
- worse: `CShadows::CastShadowEntityXY`'s draft (7086b0) goes from 229 to 2547 bytes, and five matched functions differ
  on operand order or x87 stack order: `FlyAIPlaneInCertainDirection` (423000, 13 bytes, Android's `Max(step, 1.0f)`
  included), `FlyAIHeliInCertainDirection` (429a70, 4), `CAutomobile::ProcessControl` (6b1880, 4),
  `CWaterLevel::CalculateWavesForCoordinate` (6e6ef0, 102) and `CTrain::ProcessControl` (6f86a0, 844). Each inlined
  call now has a front-end return temporary (`$T`, numbered under 32), where the ternary's result was C2's own `tv`
  temporary (`tv70$70` against `$T787$4` in a one-line test). So the result sorts as a single low-numbered operand:
  `Max(...) * unk_8d3924` loads the global first (6e6ef0), and the temporary moves the numbers of everything after it.
  Bracketed returns (`return (v1);`) change none of the five.

Maths.h was left as it is (#2396): the five functions above, and the front-end symbols the `if` and `else` add
(2026-11-14-0741-an-if-in-a-header-inline-*), have to be settled first.
