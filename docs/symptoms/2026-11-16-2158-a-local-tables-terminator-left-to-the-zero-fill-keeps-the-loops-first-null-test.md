# A local table's terminator left to the zero fill keeps the loop's first NULL test

Family: loops

**Symptom:** a loop over a NULL-terminated local table of `{const char *, int32}` built on the stack keeps its rotated
entry test of the first entry (`cmp ecx, ebx` or `test ecx, ecx` with the first string's address in the register it was
stored from), where yours folds it away, and with it the colouring changes (the original's `this` and arguments live on
the stack, yours in registers). Seen in `CAtomicModelInfo::SetupVehicleUpgradeFlags` (4c4570).

**Try:** write the terminator as `{NULL}`, leaving the id to the zero fill. 4c4570 went from 43 masked instructions off to
a match with `{NULL}` (or `{0}`) on both tables. `{NULL, 0}` on both folds the test; leaving the terminator out entirely
keeps the test but colours differently (47); mixing the forms gave 78 and 105. A cast through an integer, `char *`, an
`int32` field and a constructor-built table all still folded.
