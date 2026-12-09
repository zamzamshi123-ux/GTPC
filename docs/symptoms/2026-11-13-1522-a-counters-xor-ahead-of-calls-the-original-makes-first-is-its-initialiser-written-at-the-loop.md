# A counter's `xor` ahead of calls the original makes first: its initialiser is written at the loop, not at the declaration

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: order

**Symptom:** the draft zeroes a callee-saved register (`xor ebp, ebp`) among the pushes of a call, and the original
has the same `xor` two calls later, just ahead of the loop that counts in that register. Everything between is the
same instructions. `CCam::Process_DW_BirdyCam` (51b850, a draft): `int16 nNumLamp1 = 0;` declared with the other
counters at the top of the block, as Android has it (`int16 nNumLamp1 = 0, nNumLamp2 = 0;`), zeroes ebp ahead of the
first `FindObjectsInRange`; the original zeroes it after the second.

**Try:** cl leaves an initialiser where the source has it when calls come between it and the first use (the register
is live across them either way, so nothing moves it down). Declaring the counter, with its zero, right ahead of its
loop gives the original's place: four of the draft's fourteen hunks went (the `xor` and the float code scheduled
round it differently). `nNumLamp2` was already declared at its own loop in that draft, for another reason (it stays in memory
there). The function is still a draft, its frame being another arrangement, so this is a statement's place read off
the asm and not yet a match.
