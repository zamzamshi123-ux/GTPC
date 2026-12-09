# A test repeated inside a loop that libGTASA drops is still in the original's text

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** the original tests a loop's own condition again inside the body (`cmp ebx, eax; jge` round a call, with
`PedInGroup < NumPedsInGroup` in `CPopulation::AddToPopulation`'s group loop), or a latch has extra tests that are always
false there (`PedInGroup + 1 > NumPedsInGroup`), and libGTASA's code and line table have neither.

**Try:** write the test in. clang works out that it always holds and drops it, rows and all; cl 13 has no range
propagation, so it keeps it, and here it also put `PedInGroup` in a register (ebx) for the whole loop where the draft
kept it in memory. In `AddToPopulation` `if (PedInGroup < NumPedsInGroup) { RandomFraction = ...; if (pFirstPed) ... }`
took the draft from 60 masked instructions to 29, and the latch's `PedInGroup + 1 > NumPedsInGroup ||` cleared the latch.
The same function's `if (bMoreCopsNeeded)` arms sit in a lexical block of libGTASA's DWARF that starts before them:
the rest of the function nested in `if (ms_nTotalPeds < MaxNumPeds || bMoreCopsNeeded) { ... }`, with the comparison
written again (the original's second `fcomp`), gave the original's `je` to the shared return and `jmp` to the cop arm.
