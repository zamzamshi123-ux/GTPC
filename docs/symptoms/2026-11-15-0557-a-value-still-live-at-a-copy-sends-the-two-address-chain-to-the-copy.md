# A value still live at its copy sends a two-address chain into the copy's range

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** the original copies a value first and then shifts or adds in the copy (`mov esi, ecx; shr esi, 0Bh; add
esi, 2`), where yours does the arithmetic in the value's own register and copies the result last (`shr eax, 0Bh; add
eax, 2; mov edi, eax`), or the other way round. For `NumSectors = (Size >> 11) + 2;` C2 coalesces the shift and add
temporaries with `Size` when `Size` dies at that statement, and with `NumSectors` when `Size` is still used after it.
The colour log shows it as which named range carries the chain's cost: in CAEBankLoader::readAudioStreams (4dfe30)
`Size` at 336 and `NumSectors` at 168 with `pRequest->NumBytes = Size;` written before the NumSectors line, and the
other way round (NumSectors 336, Size 168) with the store after it. The scheduler can still put the store first, so
the original's store-before-copy order in the asm doesn't mean the source had it first.

**Try:** when the copy-first form is wanted, put a later use of the source value (here the NumBytes store) after the
statement that computes from it, and read the colour log's two ranges to confirm before try-func. In 4dfe30 that order
also gives the original's BankOffset reload (the store then sits between the two reads), and leaves one priority gap:
pSound needs one more reference in the join block (#2451's 56 points there) to beat NextOffset on order.
