# A returned select's added constant is the value written second, so the bytes give the test's sense

Family: flow

**Symptom:** a function that returns one of two constants on an integer test is if-converted to `setcc; dec; and;
add` (no branch), and ours differs only in those instructions: `setne; dec; and eax, -29; add eax, 28` where the
original has `sete; dec; and eax, 29; dec eax`. `CCustomCarEnvMapPipeline::pluginSpecMatStreamGetSizeCB` (5d8dd0):
Android's `if (ms_specularMapPluginOffset == -1) return -1; return sizeof(...);` is 6 bytes off.

**Try:** write the two values the other way round. cl 13 computes `c ? A : B` as `((set(!c) - 1) & (A - B)) + B`: the
value written SECOND (the `else`, the fall-through `return`, a ternary's third operand, the second if/else
assignment) is the constant added at the end (`dec` for -1, `add eax, k` otherwise), and the `setcc` tests the
negation of the condition as written. Measured on seven spellings of one getter (cl 13, game flags): `if (c) return
A; else return B;`, `if (c) return A; return B;`, `return c ? A : B;` and `r = c ? ...` as an if/else all gave the
same bytes as each other, and the reversed test with the values swapped gave the other form; nothing else moved. So
`if (x != -1) return 0x1c; else return -1;` is the only order that gives 5d8dd0's `and 29; dec`.

libGTASA's rows can't tell the two orders apart (r15c puts the select on the `return -1;` row at depth 2 for either),
but they did show something else there: the offset's load is on 1464:44, the line of the DWARF's unused `pExtData`
(`[no location]`), so the original declared it before the test and the test's load was merged into its macro's.
`CustomSpecMapPipeMaterialData *pExtData = SPECMAPPIPEDATAPTR(pData);` ahead of the test keeps cl's bytes and gives
`tools/line-diff.py` 0 hunks (with `SPECMAPPIPEDATAPTR` in the prelude; `*SPECMAPPIPEDATAPTRPTR(pData)` is one column
off, crI).
