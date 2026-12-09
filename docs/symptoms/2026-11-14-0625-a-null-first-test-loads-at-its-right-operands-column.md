# libGTASA's columns tell a NULL-first test from the other spellings

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: evidence

**Symptom:** you want to know whether the original wrote a pointer test `NULL != p` (which VC6 treats differently,
symptom 0548-null-first) or `if (p)` / `p != NULL`, and Android's text only has the decompiler's spelling.

**Try:** read the test's rows in libGTASA (`tools/lines.py ... --cols`). Under Android's r15c clang the compare of an
`if` condition gets the condition's first column, and so does the load of `p` when `p` comes first. In `NULL != p` the
load of `p` gets a row of its own at `p`'s column, before the compare's row at `NULL`'s (scratch: `if (NULL != t)`
gives `12:17` then `12:9`; `if (t)` and `if (t != NULL)` give one row at column 9). So a test whose load and compare
share the condition's first column wasn't written NULL-first. `if (p)` and `p != NULL` can't be told apart this way.

Found on MatFXMaterialStreamRead (811410): libGTASA's five texture tests load at the condition's first column
(1097:21, 1117:26, 1164:21, 1199:21), so FAKEMATCH #2316's `!= NULL` can't be replaced by `NULL != texture` on that
evidence, though VC6 sizes both at 520. Assignments are different: a store's row is at the `=` (1104:42 for
`bumpMapData->texture = texture;`), and a declaration's initialiser at the declared name (1065:37).
