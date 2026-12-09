# A colour pick charges ebx for every byte range live across calls

Family: locals

**Symptom:** a callee-saved range with `free: ebx ebp` takes ebp where the original has it in ebx, and the colour log's
`pick` line shows a charge on ebx alone (`pick id=224 ebx=2000 ebp=0 -> ebp`) that no `prefer: ebx` explains.

**Try:** the pick (C2 10727e97) adds 100 * weight for each uncoloured neighbour with weight > 0 whose only free register
is the candidate. A byte value (a bool local, a constant stored as a byte, which includes the EH state's byte stores and
`b = false`) can only use eax, ecx, edx and ebx, so across a call its free set is ebx alone, and every such range live
at the pick charges ebx. With ebx at 0 the pick takes it before ebp by class order. In 6513a0 the charge (2000 at
tv1778's pick, 2100 where the constant 4 is live too) is what gives tv1778 ebp and pAnim ebx, the original's swap; a
`volatile` bIsUpsideDown only took it to 1800. Look at the function's bool locals and byte-stored constants (their
weights, and where they're live) before looking for one more range in a block.
