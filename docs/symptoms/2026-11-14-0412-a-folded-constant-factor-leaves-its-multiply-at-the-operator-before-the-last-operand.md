# A folded constant factor leaves its multiply at the operator before the last operand

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a product of three factors where one is a loop constant (`fRotationDirn`, 1 then -1 in an unrolled loop)
and one a literal. clang folds the two into one constant, so the line table keeps only one multiply row, and that row's
column tells which factor came last in the text.

**Try:** read the multiply's column against the remaining variable's. r15c clang on a scratch copy of
`CPlane::PreRender`'s propeller loop (6c94a0, three tabs, `SetComponentRotation(m_aCarNodes[nCompStatic], 1, X, true)`):
- `fRotationDirn * m_fPropellerAngle * 2.0f` (Android's text): the member's load at its own column, the multiply at the
  last `*`, 18 columns later;
- `fRotationDirn * 2.0f * m_fPropellerAngle` and `2.0f * fRotationDirn * m_fPropellerAngle`: the multiply at the `*`
  just before the member, 2 columns ahead of its load;
- the member first (`m_fPropellerAngle * fRotationDirn * 2.0f`): the multiply at the last `*` again.

libGTASA.so's line 1150 has the load at 82 and the multiply (and, in the loop's second copy, the folded `-2.0`) at 81, so
the original wrote the two constants first, with no space before the member (`fRotationDirn*2.0f*m_fPropellerAngle`,
which puts the member at 82 from the argument's start at 63). In cl that spelling gives the same bytes as Android's, so
it didn't replace #2371's bracket.
