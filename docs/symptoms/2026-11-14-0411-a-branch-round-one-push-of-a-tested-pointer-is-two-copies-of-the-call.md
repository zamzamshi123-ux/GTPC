# A branch round one push of a tested pointer is two copies of the call, the second on the NULL path

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original tests a pointer and pushes it or a literal 0 as a call's argument (`test eax, eax; ... je;
push eax; jmp; push 0`), then makes the call once and pops it with the next call's arguments (`add esp, 14h`). Every
`p ? p : NULL` spelling in the argument folds to `p`, a `?:` whose arms aren't the same tree gives `neg / sbb / and`, and
an if/else with the call in each arm pops at the join. `CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB` (5d8cd0)
was a draft for that through some forty forms.

**Fix:** the rest of the function written twice, once in `if (p) { ...; return x; }` and once after it, with `p` (or
NULL) in the second copy's call. On the second path cl knows `p` is 0 and pushes the constant, and cross-jumping merges
the two copies from the call to the end, which leaves exactly the original's branch round the one push. Measured on
5d8cd0: `if (pData) { Copy(pData, &diskData); RwStreamWrite(...); return stream; }` followed by the same three
statements matches, and so do an `else` holding them and NULL for pData in the second copy. The original's line table
(`lines.py --cols` in ../gtasa-android) shows it: the write and the `return` are at column 3, two tabs deep, so inside the
`if`, and the copy after it has no rows, because clang deletes a path that passes NULL to an inlined callee that reads
through it.
