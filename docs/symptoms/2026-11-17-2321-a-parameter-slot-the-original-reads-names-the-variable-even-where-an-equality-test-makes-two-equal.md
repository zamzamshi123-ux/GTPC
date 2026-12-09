# A parameter slot the original reads names the variable, even where an equality test makes two equal

Family: calls

**Symptom:** Android's text passes one name where an equality test just above makes another equal (`X1 == X3`, then
`RenderWaterTriangle(X1, ..., X1, Y3, P3)`), and the draft keeps that value in a register across the call's CRenPar
copies, where the original reads two different parameter slots for the two pushes. In `CWaterLevel::
SplitWaterTriangleAlongYLine` (6ee5a0) the original's seventh push is `mov ecx, [esp+88h]`, 0x30 above the slot the
first push reads, which is X3's slot against X1's. With Android's X1 in both places cl reads X1's slot once and pushes
it twice. The outer test is the same kind of thing: the original has `cmp esi, edi; jge` with esi Y1 and edi Y3, and
`Y3 > Y1` gives `cmp edi, esi; jle` with the same registers.

**Try:** read the name off the slot the original loads. cl doesn't put one variable for another after an equality
test, and it keeps a comparison's operands in source order, so the slot and the `cmp`'s operand order are the source's.
libGTASA can't tell such names apart (clang's GVN replaces one by the other after the `bne`), so where Android's
decompiled text and the PC slots disagree, the slots win: 6ee5a0 matches with X3 as the seventh argument (the vertex
X3, Y3, P3, as the other two arms pass it) and `if (Y1 < Y3)`, which closed FAKEMATCH #2769 without a code change.
