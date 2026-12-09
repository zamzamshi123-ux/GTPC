# 2026-11-18: pluginEnvMatStreamWriteCB's NULL path (#2390), notes only

**Done.** I tried 13 forms of `CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB` (5d8cd0) with
`try-func.py --diff`. The source is unchanged, and the FAKEMATCH tag stays.

| Form | Result |
| --- | --- |
| Android's text (no test) | 0x38 bytes, no branch |
| `Copy(pData ? pData : NULL, ...)` | 0x38 bytes: cl folds the ternary |
| `if (pData) Copy(pData); else Copy(NULL);` then one write | longer: two calls kept |
| `if (pData) { block with tempData; Copy; }` then the write | 0x3f bytes, the copy skipped on NULL |
| `if (pData == NULL) Copy(NULL); else Copy(pData);` then the write | fails |
| `if (!pData) { Copy; write; return; }` then the other copy, with or without `else` | 0x3f bytes: `jne`, `push eax` on both paths |
| the current fallthrough after `if (pData) { ...; return stream; }` | matches |
| the same with `else`, with NULL or pData on the second path | matches |
| Android's `{ tempData; Copy; }` block on both paths | matches |
| `while (pData) { ...; return stream; }` then the fallthrough | matches |
| `*ppData` read again in each place, no pData local | matches |
| `if`/`else` that each copy and write, one `return` after | matches |

**Learned.** The original's `push eax; jmp; push 0` is two copies of the copy-and-write that cl cross-jumps from the
call on. Any form with two complete copies matches, and any form with one fails, so the bytes can't choose a spelling.
The one `return` after an `if`/`else` matches too, but libGTASA's line table puts the return inside the `if`, so that
one is out. See symptoms/2026-11-18-2130-a-push-of-a-pointer-or-zero-before-one-call-is-two-call-sites.md.

**Decided.** I left the code as it is. Each matching form is as much a guess as the current one, and the tag already
says that. I didn't narrow it, because the guess is the same size whichever form is used.

**Next.** Nothing from the bytes. Only another build's line table or a symbol-level source could decide this. A later
pass should close #2390 as undecidable instead of trying more forms.
