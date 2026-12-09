# A global tested after loops that break on it is threaded past the test; a local copy of it is not

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** loops that `break` once a global is set (`if (CReferences::pEmptyList) break;`), then a final
`if (global) { ... }`. The original's breaks jump to the final test (`test eax, eax` with the pops of ebx/esi/edi next
to it), and the draft pushes the callee-saved registers before the first test and its breaks land inside the final
block. The block log says why: `retarget known jmp@71 L21661@72 -> L21668@114` (and one per break) sends each break
past the final test, as the optimiser knows the global is set on that path. `CEntity::RegisterReference` (571b70), 36
bytes.

**Try:** copy the global into a local and test the local (`pNewRef = CReferences::pEmptyList; if (pNewRef)`): the
`known` threading doesn't see through the copy, so the breaks go to the test (`retarget known ... -> L21273@112`, the
copy's line), as in the original, and the function matches. So the original's final test wasn't on the expression the
breaks test; the copy ahead of the test is the plainest form of that (#1807).
