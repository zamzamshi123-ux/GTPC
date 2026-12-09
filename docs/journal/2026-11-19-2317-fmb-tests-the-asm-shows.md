# 2026-11-19: fmb, two Population.cpp tests the asm shows become notes (#1082, #2529)

**Done:** comments only, so neither exe's bytes change. Both tags are tests the original's code executes exactly as
written. cl 13 adds no test the source lacks (docs/decompiling.md, "Statements the asm shows"; fm1's #2758 and fm8's
#2538 closed on the same rule). In each case libGTASA has no row for the test because clang drops a test it can prove
false, rows and all.

- **#1082** `CPopulation::PickRiotRoadBlockCar` (6144b0): `if (C < 0) continue;` in both loops. The original tests
  the strength-reduced index with `test edx, edx; jl` to the loop's step, before the list compares. libGTASA leaves two
  row-less lines between MI's line and the test's (5 apart, where Android's text has them 3 apart). spl3's splice gives
  libGTASA's 268 bytes and DWARF with the test or without it, and solo59 measured that the `C >= 0 &&` spelling puts
  the row 10 characters later.
- **#2529** `CPopulation::AddToPopulation` (614720): the group loop's latch, `if (PedInGroup + 1 > NumPedsInGroup ||
  NumPedsInGroup <= 1) return bMorePedsNeeded;`. The original tests the two in that order and then returns, ahead of
  the loop condition. libGTASA keeps `NumPedsInGroup > 1` at line 0, and spl3 measured that with no test there its
  code differs (4216 bytes against 4204), so a test is there on mobile too. Android's single `<= 1` is 94 bytes off
  under cl (r5).

**Next:** the other classes from the triage are on #3296 for the maintainer's rulings.
