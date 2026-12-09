# A bracketed int-to-float cast delays its fmul a cycle

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: floats

**Symptom:** at a call taking `x / 255.0f` of an integer (`fild; fmul; fstp [esp+n]`), the original issues an integer
instruction (another argument's store, a bool's `xor eax, eax`, its `and`) ahead of the `fmul`, and ours issues the
`fmul` as soon as the `fild`'s 3 cycles are up. Bracketing the quotient or adding brackets round it does nothing or is
worse.

**Try:** bracket the cast, `((float)Accel) / 255.0f`. The brackets are a `#615` scheduler node between the `fild` and
the `fmul` (the `sched node` lines show it), so the `fmul` is ready a cycle later and the integer instruction goes
first. Matched `CAEVehicleAudioEntity::ProcessDummyJet` (501960, 6 bytes off) and `ProcessPlayerJet` (501650, 14 bytes
off), with both ratios bracketed alike. Other drafts said to differ the same way (#1887: AddAudioEvent 506800,
DoTankDoomAiming 73d1e0, ApplyFriction 545980) are worth trying it on wherever an `fild` feeds the late x87 instruction.
