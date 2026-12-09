# A local Android declares and never uses names a subexpression

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: locals

**Symptom:** a draft is Android's text and differs only in x87 operand order (the x term of a `DotProduct`, the
locals-count tie of 2026-11-09-1505 and 2026-11-13-0308) and in one instruction's place (`add esp, 18h` straight after a
call, where the original has it two loads later), and Android's declarations have locals its code never uses.
`CPhysical::ApplySoftCollision(CPhysical *)` (54a2c0): `float TurnMassA, TurnMassB;`, and
`Ma = 1.0f / (1.0f / (MassMultA * m_fMass) + CrossProduct(...).MagnitudeSqr() / (MassMultA * m_fTurnMass));`.
Dead `int` locals (1 to 34) fix the dot product at 1, 2 and 7 mod 8 and never the `add esp`.

**Try:** give the unused local a part of the expression its name suggests, in a statement of its own:
`TurnMassA = CrossProduct(...).MagnitudeSqr() / (MassMultA * m_fTurnMass); Ma = 1.0f / (1.0f / (MassMultA * m_fMass) +
TurnMassA);` (and the same for `TurnMassB`, `Mb`). The code is the same, as cl keeps the value on the x87 stack, but each
is one more valued local, which is the count the dot product wanted, and one more node ahead of scheduling: the
logging compiler's block for the last branch has ten `#615` pseudo-instructions with `TurnMassA` where it had nine. The
scheduler cuts a block into regions of 80 instructions, and the draft's region ended exactly at the second
`CrossProduct` call (a `sched region` of 82 nodes, the next one starting `add esp, 24`, issued in its first cycle).
With the local the cut falls one instruction earlier, the call starts the next region and the `add esp` comes after
the second load, as in the function's other branches. Android's compiler folded the locals away, so its
decompilation couldn't see where they were used: read every declared-and-unused local of Android's as a hint that a
subexpression had a name. In `ApplyCollision(CPhysical *)` (548680) the same two locals fix its three dot products but
leave a `MagnitudeSqr` sum in another order, so there they aren't enough (FAKEMATCH #2116).
