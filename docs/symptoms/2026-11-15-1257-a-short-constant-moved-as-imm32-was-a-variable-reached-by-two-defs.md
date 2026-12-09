# A short constant moved as imm32 was a variable reached by two defs

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: data

**Symptom:** a function returning a `short` sets a constant with `mov eax, 0FFFFF827h` (or into esi), where cl gives
`mov ax, 0F827h`. The same demanded-bits pass that folds a movzx (1072C8AB in C2's global optimiser, ida/movzx)
widens a 16-bit def to 32 bits when its destination is a variable that only its low 16 bits are needed from, as a short
return value: `mov r16, imm16` becomes the shorter `mov r32, imm32`. A constant returned directly is the return's own
operand, not a variable's def, so it stays `mov ax, imm16`. The constant is substituted into its uses earlier
(10734D48, the first stage of the global optimiser) whenever exactly one def reaches the use: through a call (if the
local's address doesn't escape), through a `long` local or a cast, a constant `static const`, or in a block of its own.
It stays a variable only when a SECOND def reaches the same use: `short r; if (!k) r = -2009; else r = h(); return r;`
gives `mov eax, -2009` on that path after the return block is copied back. Type has no effect, and an escaped local
stays in memory (s.cpp in ida/movzx/kit).

**Try:** find which other def shares the constant's return. Its register is that web's colour. In 4e7990
`GetMovieMedia`, invalidTrack is in eax, so it shared a return with the two early returns' call results
(FSpGetFInfo, OpenMovieFile), not with NewMovieFromFile's err in esi. Nesting the first two calls (`if (err == noErr)
{ ... }` falling through to one final `return err;`) with `if (!track) err = invalidTrack; else { ...; return err; }`
gives the original's exact `mov eax, 0FFFFF827h; pop esi; add esp, 128h; ret`. But that shared return pulls esi's save
to the entry (or to just after the first early return that doesn't share it), which is f2598's shrink-wrapping
condition (1077bb72), where the original's early returns leave after the restore. Still a draft.
