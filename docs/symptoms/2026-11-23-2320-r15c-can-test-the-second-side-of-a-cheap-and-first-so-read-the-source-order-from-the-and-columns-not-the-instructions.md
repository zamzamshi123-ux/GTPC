# r15c can test the second side of a cheap `&&` first, so read the source order from the `&&` columns, not the instructions

Family: order

**Symptom:** PC's code tests `A` before `B` in `A && B`, and libGTASA tests `B` first. That reads like the two
revisions writing the operands in different orders, and an RV note can rest on it. `CGameLogic::Update` (442ad0) had
such a note (rvn): PC tests `TimeSinceEvent` first (442dc1, 4430d5, 443467), and libGTASA compares
`OldTimeSinceEvent` first.

**Try:** read the order from the columns. When both sides are cheap compares of values already loaded, r15c may test
the second one first, and the instruction order then says nothing about the text. rvs (#3980) spliced PC's order,
`if (TimeSinceEvent > 3000 && OldTimeSinceEvent <= 3000)`, into Android's file. r15c compiled it to libGTASA's code,
with the `OldTimeSinceEvent` compare first. In libGTASA that compare (`cmp r0, r1; bhi`) is on 309:35 and the
`TimeSinceEvent` one (`movw r0, #0xbb9; cmp r5, r0; blo`) is on line 0 at :35. Both are at the `&&`'s column, and the
same holds for the two other copies of the test. The next line's test, `TimeSinceEvent > 3000 && !TheCamera.m_bFading`,
has its `&&` at the same column (315:35). Two lines that share the first operand put their `&&` at one column only if
the first operand is the same text. Android's `OldTimeSinceEvent <= 3000 && ...` would put the first line's `&&` 4
columns right of the second's. So PC's order is libGTASA's, and the note became a note of that evidence
(gamelogic.cpp:218-224).

Our columns are 6 to the left of libGTASA's on all six of these lines, as if the first operand were spelt 6 characters
longer. Nothing explains that yet, and it doesn't change the order. The note marks it.
