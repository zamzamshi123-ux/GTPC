# A loop's branch on an `&&` column means a folded second term

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** libGTASA's rows for a `while` line put the compare and branch at a column past the keyword, but the code
tests only one condition. For example, 71a220's line 1561 is `[9 41~]`: the load is at 9 and the branch at 41. On PC
the original tests the same condition twice on the way into the loop (a guard, then a second `cmp byte ptr [esi], 0;
je` after `push edi`), and the loop's bottom test jumps past the second one.

**Try:** r15c (Android's clang, compiled as line-diff does) puts a `while`'s or `for`'s compare and branch on the
keyword's column for one test, and for `&& true`, `|| false` and `|| flag` too. It moves them to the `&&` column only
when the `&&`'s right-hand term is one LLVM folds away later: a local `bool f = true;`, a GNU statement expression, or
the same test repeated (`*p != '\0' && *p`). So the original's condition has a second term. cl 13 folds a constant
flag before it makes any code, so on PC the term must be a real second read. `while (*pNewStringChars != '\0' &&
*pNewStringChars)` matched 71a220 (FAKEMATCH #2647, as the term's text isn't known). An `if (*p)` round the loop
doesn't work instead: cl gives it and the loop's test one shared load.
