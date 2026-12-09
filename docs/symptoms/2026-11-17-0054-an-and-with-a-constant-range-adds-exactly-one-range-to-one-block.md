# An AND with a value that's already a constant range adds exactly one referenced range to one block

Family: locals

**Symptom:** the colour log says a range's priority is a point or two short, or another range's a point or two high,
and you want to know whether one more referenced range in a particular block would be enough before hunting for the
statement. The usual no-code probes don't add a range in cl 13: KeepIt, casts on an index, a named local copied from a
member and used once, a bool or float local for a compare, `== true` round a float compare and brackets are all
folded before colouring (prios unchanged), and a probe store adds a block or moves code.

**Try:** AND an index or byte value in that block with a value that's already a constant range in the function (one
the colour log's `constant` lines show with two or more costed references). The AND is done in place on the existing
temporary, so the block gets the constant's reference and nothing else, and the code differs by the one `and`. In
CTaskSimpleFight::ProcessPed (629920), `currentCombo.aComboTime[m_nCurrentMove & 11]` in the combo-time test took
tv1007 from 38 to 40 and pPed from 40 to 39 and gave the original's code but for its own `and ecx, 0Bh`; `& 7` (7 is
used once, so not a constant range) changed nothing.
