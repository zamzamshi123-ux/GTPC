# A flag set in a constant loop's last pass jumps straight to its test's true side: write the passes out

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a small constant `for` loop that sets a flag (`bResync = true;`) is unrolled whole, each pass ending in
`mov al, 1`, and the flag is tested after the loop (`cmp al, bl; je`). In the original the last pass has no `mov al, 1`
and jumps (`jmp`, 2 bytes) straight past the test to the true side, so its optimiser threaded the flag (a `retarget
known` in the `blocks` log), which ours never does for the unrolled loop. `CPedGroupIntelligence::Process` (5fc4a0), 2
bytes, after many agents tried the flag's type, initialisers, loop forms (`while`, do-while, counting down), testing it
twice and statement moves.

**Try:** write the passes out as separate `if` statements with constant indexes (eight here). The listing is the same
apart from the last pass, which now jumps to the true side, and the function matched. Same family as
2026-11-13-0356 (a loop cl unrolls whole changes code elsewhere); there the difference was an x87 add, here block
layout.
