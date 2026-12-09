# Resets written before an if/else that the original has after it keep a global byte in a callee-saved register

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a local the original keeps in a callee-saved byte register (`mov bl, 1` ... `test bl, bl`) stays in
memory, and a global byte the original reloads into a scratch register after each call (`mov cl, [Details+19h]`)
takes that register instead. In the original, a run of resets (`mov ebp, esi; mov [..], 0; mov [..], 0; mov bl, 1`)
sits in the join of an if/else that tests the global byte, where Android's text, and the draft, set them before it.

**Try:** move the resets after the if/else. cl moves no store across a branch, so the join is where the original's
source had them. The global byte's range then ends at its last test and no longer reaches the resets' block (n=7 in
`CFont::ProcessCurrentString`, 71a220), so its #2451 priority falls from -38 to -58 and the local (-52) is coloured
first. With the other stores put after the branches they follow in the original (an else-arm store of TempCoorx = x
in both arms that set it, and fCurrentX's 0 in an else arm), 71a220 went from 45 masked instructions to 3. Generalises
#2616's repeated store: look in the original's join and else blocks for stores the draft makes before the branch.
