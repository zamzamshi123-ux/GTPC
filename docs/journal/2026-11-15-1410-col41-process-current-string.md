# col41: CFont::ProcessCurrentString (71a220) matches

- **What column 41 is.** I compiled Android's font.cpp with line 1005 replaced, with r15c and line-diff's compile_unit,
  and read the rows of each candidate. These all put the branch on the keyword's column: `while`, `for (;;)`,
  `for (; c; )`, a condition variable, a comma expression, a ternary, `&& true`, `|| false` and `|| flag`. These put it
  on the first `&&`'s column: an `&&` whose right-hand term LLVM folds later (a `true` local, `!bDone` on a `false`
  local, a GNU statement expression, `&& *pNewStringChars`, `&& *pNewStringChars != '\0'`). So libGTASA's 41 is an
  `&&` with a folded term. Android's text puts that `&&` at 34, so the original's first term is 7 characters longer
  than `*pNewStringChars != '\0'`, and the folded term leaves no row. No text I tried gives exactly 41 without an
  invented cast.
- **cl 13.** `&& isAscii` with `bool isAscii = true;` (the DWARF lists isAscii at 1553 as const 1) and `&& 1` change
  nothing, as cl folds them first. A real second read, `&& *pNewStringChars`, `&& *pNewStringChars != '\0'`, or
  `*pNewStringChars && *pNewStringChars != '\0'`, gives the original's second entry test with its own load, and the
  function matches (3 masked -> 0). Accepted as FAKEMATCH #2647 with colour2's asm-only store placement.

Helpers (~/.cache/gtasa-pc/helpers/col41/, paths set for .wt/col41): var.py compiles Android's font.cpp with lines replaced and prints the function's rows on
those lines, orig.py and rows.py print libGTASA's rows with instructions, and spec1.py is the cl variant spec for
near3's rv.py.
