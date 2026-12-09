# 2026-11-15: tonight's form changes checked against libGTASA's rows and the DWARF (audit)

**Done:** after #2599 (our #2597 split a `||` that libGTASA has on one line), I went through every source change of
form that zsrv's merged PRs #2555-#2609 made to matched functions, and checked each against libGTASA's rows and
columns, Android's text and the DWARF. Two forms changed: one wasn't what the rows show, the other wasn't what the
DWARF shows. Both still match. Nothing else contradicts the evidence, so no FAKEMATCH issue was opened. The full
table is in the PR body.

- `CCarGenerator::CheckIfWithinRangeOfAnyPlayers` (6f2f40): #2582's area test was `((a && b) ||` over two lines. Row
  705's columns (30, 33) are the text without the inner brackets, `a && b ||`, exactly. In row 706 the `&&` sits 3
  columns left of where a second `if` written like the first would put it, which a continuation line's indentation
  can do. Android's two ifs, and an else-if, are 79 bytes off: they lay the first `return false` out inline, where
  the original's falls into the shared return. So the join stays, without the brackets.
- `CAutomobile::GetCarRoll` (6a6010): the DWARF has one local, fRoll, declared at 11791 on the same line as the
  inlined Magnitude2D call, and no fMag. `float fRoll = ...Magnitude2D();` and fRoll used throughout gives the same
  bytes.
- Some forms that look odd are backed. 71e5d0's nested `if (a ^ b) if (P(...))` is ONE line in the original (753-766
  in a row), and the call's column (+49 from the first load) is that text's, not `&&`'s (+47). 6cf1a0's swapped
  pFrame/pParentFrame roles are the DWARF's location lists (pFrame is r11, then the walking r6). 6ea260's two
  statements per line are as far as the rows go: the subtraction is 52 columns right of the add, which Android's
  single expression can't give.
- The rows can't settle two things, and nothing contradicts them: 6ed9a0's `bRenderSegment = true` at the top of the
  loop body (there are free lines at both places), and which call sites use the getters of the inline-copy PRs. A
  trivial getter leaves no DWARF inline record and no row, so only the unit is proven.
- Method: tools/line-diff.py, then tools/line-diff-fixup.py for the 14 that didn't compile in Android's file (13
  then did). For a joined or split condition, compare the columns of every candidate text with `--text` copies. The
  folded statement's first line is enough to tell `((a && b) ||` from `a && b ||`.
