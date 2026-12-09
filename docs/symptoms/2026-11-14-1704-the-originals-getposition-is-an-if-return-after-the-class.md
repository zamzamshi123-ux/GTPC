# The original's CPlaceable::GetPosition is an if/return defined after the class

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: order

**Symptom:** libGTASA's DWARF has both `CPlaceable::GetPosition` overloads declared in the class (Placeable.h:75 and
76) and defined after it (decl_line 127 for the const one, 137 for the other), and the inlined copies' rows are all at
129:5 and 139:5. r15c puts an if's or a ternary's rows at the condition's first column, so column 5 is `m_pMat` in
`\tif(m_pMat)` (a tab counts one column; `\treturn m_pMat ? ...` gives 9, and `if(!m_pMat)` gives 6 for the load).
The inlined `CSimpleTransform::GetTranslate` is called from Placeable.h:131 and 141, two lines below the test, so the
body is `if (m_pMat) return m_pMat->GetTranslate(); return m_transform.GetTranslate();` with no `else` (an `else` puts
the second return three lines down). The class's other inlines are after it too, in this order: GetMatrix 114,
GetPosition 127/137, GetRoll 147, GetHeading 161, GetRight 175, GetForward 182, GetUp 189, SetPosition(x, y, z) 199,
SetOrientation 217, SetHeading 234, TransformIntoWorldSpace 255 and 266 (SetPosition(const CVector &) and
HasFullTransform are in the class).

**Under cl 13**, the switch from Android's in-class ternary moves the valued-locals count (docs/symptoms/2026-11-09-1505-*)
of every function that reads a position: 24 matched functions flip (table in docs/journal/2026-11-14-1704-*), and the
workarounds that had compensated for the ternary go: the FAKEMATCH counts of #831, #1270, #1790, #2099, #1684, #2251,
422620's #1328 locals, and Android's own locals that had been dropped (SqrDistToTarget, CarToTarget, Distance, DistSqr,
MINHEIGHT, bVisibleForCamera, NewVal, bShine) all come back. The `else` form is worse (it also flips the Stats and
PedGroup pads), and moving the class's other inlines after it as well flips the pads and 4c2610 without fixing anything.
