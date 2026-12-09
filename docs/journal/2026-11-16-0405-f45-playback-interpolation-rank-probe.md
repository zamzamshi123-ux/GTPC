# 2026-11-16: f45: PlayBackThisFrameInterpolation's two rank equations

**Done.** `CReplay::PlayBackThisFrameInterpolation` (45f380) is still a draft, 21 -> 8 masked (rank-drafts), 46 -> 20
bytes. A probe in case 5 (a dead `if (bDebug)` block with three locals and 33 `pPacket[k]` terms) satisfies both rank
equations: the GetSlot flag tests in cases 2, 15, 17 and 18 and the three `unk * (1 - Interpolation)` products now load
as the original's.

**Measured requirement:** every late temporary +160 (five pools; 1 - Interpolation's tv1898 -> 2058, in 2048..2078),
and case 18's `$T`s split so that rank(`$T` at the `if`) <= rank(tv1621) < rank(`$T` at the argument). The brief's
`tv1461 = 1565 (mod 1024)` assumed consecutive `$T`s (symptom 2026-11-16-0405).

**Left (8):** ScaleAll's walking pointer (`do`/`while`, a shifted start and a float pointer loop don't move it; ivhook
shows the three address candidates tying on uses), and the head's and case 1's registers, which the shift didn't change.

Helpers: .wt/f45/build/rt/ (probe.py prints the GetSlot and product orders with their numbers, -r adds rank-drafts;
show.py prints a variant's hunks; d*.py are the sweeps).
