# 2026-11-13: CBike::ProcessControl is its frame (ch8)

**Done:** read `CBike::ProcessControl` (6b9250, 1,575 bytes off) against the original with stack offsets left in the
aligned diff. No code change: a note on top of the draft.

**Learned:** the "18 instructions" earlier passes counted leave stack offsets out. With them in, 257 lines differ, and
all but 14 are the same instruction with another slot, so the frame's packing is what's left, with a few operand
orders. Three groups of locals sit elsewhere: the original has a scalar slot at esp+0x14 below the first vector group
(0x18), where the draft has the vectors at 0x14 and fAdhesiveLimit/fBumpShakePad/fSideForce's slot above them at
0x20; fSteerLimitNotSkid shares that 0x14 slot in the original and fDistanceLimit/fRearFriction's slot (0x68) in the
draft; and fDistanceLimit/fRearFriction's slot is at 0x78 in the original, above pColData's and the
m_vecTurnSpeedTemp/vecWheelSpeed vector, and below both in the draft. The operand orders left (the three
`RideAnimData.m_fBarSteerAngle` products of the wheelie steering) are ranked through a C2 temporary holding the
member's address (`[tv5268+0]` in the commute log), whose rank is its number mod 4, so they'd follow from whatever
changes the count of temporaries.

Not moved by: 1 to 18 `extern int` declarations ahead of the function, fSteerLimitNotSkid declared in the outer block
or initialised to 1.0f with its `else` kept, fRearAdhesiveScalar and fBumpShakePad declared and then assigned. Android's
own form of fSteerLimitNotSkid (initialised, no `else`) is 6,453 bytes off.

**Next:** what orders the frame's slots isn't in the logging compiler's output: a log of the stack packing (which
locals share a slot, and the order the slots are laid out in) would say which local the original has that the draft
lacks, or shares otherwise.
