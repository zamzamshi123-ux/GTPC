# A bool tested by an if threads to constant returns; one returned as a value doesn't

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original ends in two exits, `xor al, al / ... ret` and `mov al, 1 / ... ret`. Android's
`bool bValid = false; if (...) { ... bValid = true; } return bValid;` gives one exit, with `push ebx / xor bl, bl` and
`mov al, bl` (`IsDummyPointerValid`, 532730, #613). The block log has no `retarget known` line, and the constant 0's
temporary stays alive (`constant bucket=0 ... refs=2`), so it gets `bl`.

**Try:** test the bool before returning: `if (!bValid) return false; return true;`, or `if (!f()) return false; return
true;` on an inlined bool function. Then the optimiser threads each outcome to its own return (`retarget known jmp@...`),
and the constants are dropped (`refs=0`). Both forms match 532730.
