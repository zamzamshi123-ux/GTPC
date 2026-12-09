# An array index's row on the line is an inline getter the original called

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: calls

**Symptom:** line-diff.py's `col` hunk shows one more column on our line than the original's, at an array index
(`pColData->m_pLineArray[i].m_vecEnd`: a row at the `[`), where Android's line, written with a getter
(`pColData->GetLine(i).m_vecEnd`), has the original's columns. An inline getter's indexing is in the header's rows, so
the original's line keeps only the use. `CBike::ProcessControl` (6b9250) had it on six lines (the wheel directions and
offsets, and the resolved wheel offsets' y and z), orig 2227, 2314, 2499, 2500, 2507 and 2508.

**Try:** the getter, if the header has it (ColModel.h's `CColLine &GetLine(int32 index)`): it's the same code, and
6b9250 still matches with all six. The same function's three `fAdhesiveLimit` lines had the operand order the other way
round from libGTASA's (orig 2620: the multiply 17 columns ahead of the call, so `fAdhesiveScalar *
g_surfaceInfos.GetAdhesiveLimit(...)`), and cl gives the same bytes in either order there too.
