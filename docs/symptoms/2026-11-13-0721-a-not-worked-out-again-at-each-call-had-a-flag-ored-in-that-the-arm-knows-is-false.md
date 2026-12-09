# A `!flag` worked out again at each call had a flag `||`ed in that the arm knows is false

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** in one arm of an `if`, the original works a `bool` argument out again at each of two calls (`mov al,
[bUseRR] / test al, al / sete al / ... / push eax`, twice), where the draft works it out once and keeps it in a
callee-saved register across the first call (`sete bl / ... / push ebx`, twice). That one register then goes to the
wrong variable, an argument the original keeps in it is read from the stack each time, and byte locals change slots.
`CVehicle::DoVehicleLights` (6e1a60): 2531 bytes off, 223 lines of an aligned diff.

**Try:** look at how the other arm writes the same argument. There the calls take `bForcedOff || !bUseRR`, and the arm
in question is the `else` of `if (m_nVehicleFlags.bLightsOn || bForcedOn || bForcedOff)`, so bForcedOff is known to be
false in it. Written with the same `bForcedOff || !bUseRR`, cl drops the test of the flag (the branch into the arm is
threaded past it) but no longer shares the `!bUseRR` between the two calls, as each is now the end of its own `||`:
that's the original's code, 1585 bytes and 108 lines, with the three byte locals in the original's slots. Android has
the bare `!bUseRR` there. The sign that the flag was written is the threading itself: the original's `test
[bForcedOff] / jne` of the outer `if` jumps straight to the `mov al, 1` of the first `bForcedOff || !bUseFR` in the
other arm.

The same function had `mov [bUseFL], 0 / mov [bUseFR], 0` under one `test`: two stores of equal priority come out in
source order (2026-11-13-0354), so the left light is cleared first, where Android clears the right one first.
