# Android's line numbers aren't the original's: pair lines by the code

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a statement's rows are compared between libGTASA.so and a compile of our text (or Android's) with r15c,
on the idea that Android's source sits at the original's line numbers. It doesn't, so the comparison pairs the wrong
lines. `CTimer::UpdateVariables` is Timer.cpp:118-135 in Android's source and 369-395 in libGTASA's line table. Inlined
headers are off too: the original's CMaths::Min is at Maths.h:215-216, Android's at 43.

**Try:** pair lines by the code, not by number. With an object of our text (or Android's), align its instructions
(mnemonic and callee) with libGTASA's. Each aligned pair votes for (our line, original line), and the heaviest chain
that never goes back in either file is the mapping. Then compare each pair's columns after its indentation offset (a
tab or four spaces a depth). That's what tools/line-diff.py does. Read what's left this way:

- Several of our lines on one original line, with nothing between them, are one line in the original (a one-line if,
  `if(fAngleToTarget > PI) fAngleToTarget -= TWOPI;` in 627600). Join them before comparing columns.
- A line of ours and an original line that the chain leaves both unpaired, when the instructions put them together
  with the same columns, are a statement in another order. In CRoadBlocks::CreateRoadBlockBetween2Points (4619c0),
  the original stores TowardPlayerUnit.x on 607 before .y on 608.
- Only an inline's number of header lines can be compared (one line against two is a ternary against an if), not its
  line numbers.
