# A frameless leaf function's ret often has no epilogue row of its own

Family: tools

**Symptom:** you read a small function's return structure off libGTASA's epilogue row ([11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)), and the row covering
its `bx lr` is a test's line, or line 0, not a return or the closing brace.

**Try:** count only rets whose covering row has nothing between it and the ret: no compare, `IT`, branch or call,
in the function's own file, not line 0, and on the function's last own-file line. A leaf function with no frame has no
`pop` to carry a row, so its `bx lr` (or a conditional `bxeq lr`) often sits under the last test's row or a line-0
row, and says nothing about the source. Of the 18,646 rows epi's scan (#3559, `fm/epi/scan.py`) classified, 4096 were epilogue rows on the brace,
1615 at a statement's column, and 4086 weren't epilogue rows by that test (a frameless `bx lr` under a test's row or
line 0); 1528 had no unconditional ret.
