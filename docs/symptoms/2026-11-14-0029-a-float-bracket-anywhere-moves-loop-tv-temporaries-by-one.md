# A float bracket anywhere in the function moves two tied `tv` temporaries by one

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** two operands of one add or mul come out the other way round. The `commute` line ranks both as C2 temporaries
read through memory (`[tvN+0]`, rank (N mod 4) * 4000h), so unused locals can't turn them, because they move `tv` numbers
only in steps of 32. `CAESoundManager::Service` (4f0000): `GetPlayTime() * m_VirtualChannelSoundLengths[i]` has the
sound's walking pointer tv2782 (2) ahead of the lengths pointer tv2701 (1). `CBike::ProcessControl` (6b9250): in the
first wheelie chain, m_fTurnMass's tv5099 (3) ranks ahead of m_fBarSteerAngle's tv5302 (2), and the original keeps
source order.

**Try:** every float paren node (a bracket round float arithmetic, or a float local named for a single use) is one C2
temporary. In Service the walking pointers are numbered after the whole function, so a bracket in ANY statement, even
the last loop, moves both by 1, and removing the `freq` local moves them by -1. Two brackets (the paused loop's two
frequency products) give tv2784 (0) and tv2703 (3), and the function matches (FAKEMATCH #2340). In ProcessControl the
address temporaries are numbered roughly in source order, so where the bracket goes decides which ones move. A bracket
in the static-frames test (`CMaths::Sqr((fMoveSpeedLimit * CTimer::GetTimeStep()))`) falls between the two: it moves
m_fBarSteerAngle to tv5303 and leaves m_fTurnMass at tv5099. A rank TIE keeps source order, so the chain comes out as the
original's (FAKEMATCH #2345, with 8 unused locals for the x term). Brackets earlier, at TurnResistance's sums, move both
temporaries; brackets later, at the side stand or in the wheelie arm, move neither. So probe a few positions and read
both numbers from the commute log. Note too that `float fDummy = 0.0f; fDummy++;` probes add C2 temporaries as well,
a whole pool of 32 at a time (PrintMap tv1528 -> tv1560, CreateRoadsignAtomicA tv1098 -> tv1194 at 39 dummies), where
`int32 nUnused = 0;` doesn't. So a float-dummy "hit" can be a tv pool and not a count of named symbols.
