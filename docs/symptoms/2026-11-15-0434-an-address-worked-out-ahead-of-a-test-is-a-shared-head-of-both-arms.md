# An address worked out ahead of a test, read at fixed offsets in both arms, is a statement written in both arms

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** the original computes `slot + i * 12 + base` into a register before a compare and its jump, then reads
`[reg+20h]` in one arm and `[reg+14h]`/`[reg+1Ch]` after the join, while ours computes the address in each arm and
again after the join (the constants folded into the index each time). A pointer local gives the lea before the test but
takes the struct's member offset into it (`lea ecx, [... + 14h]`, `[ecx]`), which the original doesn't.

**Try:** write the statement that reads the shared element in BOTH arms instead of once after a `?:` or if/else:
4e0450 CAEBankLoader::UpdateVirtualChannels went from 37 to 16 masked instructions with `SoundBytes = NumBytes -
Sounds[c].BankOffset;` / `SoundBytes = Sounds[c + 1].BankOffset - Sounds[c].BankOffset;` in the two arms (Android's
SoundBytes local), where the draft had `(c == n - 1 ? NumBytes : Sounds[c + 1].BankOffset) - Sounds[c].BankOffset`.
The logging compiler's block log shows the jump optimiser's `merge hoisted` lifting the arms' identical address
computation ahead of the test and `merge sunk` their identical load-and-subtract tails after the join, so the code reads
as one address worked out before the test. A ternary with the subtraction in both arms gives the same code.
