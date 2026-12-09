# cl 13 hands out scratch registers round robin from one pointer, reset per function

Folded into docs/decompiling.md#scratch-registers on 2026-11-15.

Family: locals

**Symptom:** from some point on, the short-lived scratch registers (a call argument's `lea`, a load for a memory
operand, a value loaded and stored) are eax, ecx, edx where the original has ecx, edx, eax (or the other way round),
while the colour log, the frame and the code shape are the same. These temporaries never appear in the colour log.

**Why:** after colouring, C2's local assigner (C2 13.00.9466: walk `1075a204`, picker `1075b5ed`, the same design as
VC6's in docs/symptoms/2026-11-15-0625) walks the function's instructions in order. At each instruction it first frees
the registers of temporaries whose last use is there, then gives each temporary defined there that has no register yet
one, in this order:
1. its PREFERRED register, if that is free and the temporary doesn't conflict with it. A temporary copied into a hard
   register (a return value into eax, `this` into ecx) prefers that register, a copy of a register prefers its source,
   and an `lea` whose address is a bare base register prefers that base. This doesn't move the pointer.
2. ROUND ROBIN: starting at the pointer, the first of eax, ecx, edx that is free, can hold a byte if it needs to, and
   isn't written while the temporary lives (a call's eax, a hard `ecx` for a thiscall). The pointer then moves to the
   register after the one taken. This is the ONLY thing that moves it.
3. the first free register in eax ecx edx esi edi ebx ebp order, then a spill. These don't move the pointer either.
The pointer is reset to eax only at the start of each function (debug builds also reset it at one marker opcode). It
runs through blocks in the order the walk sees them, not the layout order. Things that take no turn: coloured ranges
(variables, split and reloaded pieces, the front-end `$T`s of docs/symptoms/2026-11-15-0704), hard registers
(`fnstsw ax`, a call's result), preference picks, and the `mov al, [m]; test al, imm` of a byte test, which is made
after this walk. A hooked logging C2 logged 1164 picks over osw.cpp, PlayerPed.cpp and the tiny cases t1 and t2a-t2d.
1046 were round-robin picks exactly as rule 2 predicts from the busy registers. 4 skipped a register that was free at
the pick, which rule 2's conflict test allows (not checked one by one). The other 114 left the pointer alone (rules 1
and 3).

**Try:** find the last scratch pick that agrees with the original and the first one that doesn't. The difference is one
round-robin pick more or fewer between them (a turn of +1 or -1). A pick made with the other two registers busy takes the
same register from any start, so it hides where the turn really starts. To LOSE a turn, look for a form where the value
is a coloured variable or a preference copy. `CPlayerPed::FindWeaponLockOnTarget` (60dc50) got its turn back with
`CVector vecForward = GetMatrix().GetForward();`: the copy's address becomes an `lea` off the matrix pointer that takes
the pointer's register by preference (126 -> 93 bytes, all its scratch spans fixed). To GAIN a turn, look for a value
that the original computes in a register of its own. `Resolutions` (745920) needs exactly one more pick at its flag
test: the original's `mov ecx, [flags]; and ecx, 1; test cl, cl` is a round-robin pick, while every form tried so far
gives a byte test that takes al with no turn. A turn that comes from a colouring difference (a value coloured into ebp
in the original but loaded into a scratch register here, as in 4c8e60) goes away only with that colouring.
