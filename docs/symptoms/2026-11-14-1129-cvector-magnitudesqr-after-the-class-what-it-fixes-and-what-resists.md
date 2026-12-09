# CVector::MagnitudeSqr after the class: what it fixes and what resists

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** with Vector.h in the original's DWARF layout (form A of 2026-11-14-1034: Magnitude in the class as
`CMaths::Sqrt(MagnitudeSqr())`, MagnitudeSqr declared in the class and defined after it as
`return (x * x + y * y + z * z);`), eleven matched functions differ on cl 13. Every inlined MagnitudeSqr() called
directly is one more C2 node (the `paren`), where Magnitude() has the same count as main's bracketed argument. That
renumbers the C2 temporaries after each direct call, and the out-of-class definition is one more front-end symbol.
Measured on e6250f999, one function at a time with `try-func.py`, then all of them with `try-func.py --all`:

| Function | Under A | What it needs |
|---|---|---|
| `CVehicle::ProcessWheel` (6d6c00) | 10 bytes | Matches with Android's unbracketed `1.0f / (1.0f / m_fMass + CrossProduct(...).MagnitudeSqr() / m_fTurnMass)`. The bracket round the quotient goes. Android's own `1.0f / fMass` is 183 bytes off, so `m_fMass` stays, as before. 1034's "same 10 bytes off" was for another spelling. |
| `CVehicle::UpdateTractorLink` (6e0050) | 30 bytes | Matches with Android's line, without the brackets round the whole `1.0f / (...)`. |
| `CPhysical::ApplySoftCollision(CPhysical *)` (54a2c0) | 86 bytes | Matches with the last branch's Ma and Mb as one statement each, as in Android's text and the DWARF (lines 3436/3437, MagnitudeSqr inlined on each), and no TurnMassA/TurnMassB there. TurnMassA/B still have to hold the cross-product term in the two one-ped branches. With those in Android's form as well, the ped-ped branch's `DotProduct(m_vecMoveSpeed, normal)` loads its x term the other way round (9 bytes). That's the valued-locals count of #1153/#2116: 1, 2, 9, 10, 15, 17, 18, 23, 25, 26 or 31 more `int nUnusedN = 0;` locals match, and 0, 3-8, 11-14, 16, 19-22, 24 and 27-30 don't. The DWARF has TurnMassA/B with no location, so the original's two extra valued locals are somewhere else. |
| `CVehicle::ProcessBikeWheel` (6d73b0) | 16 bytes | fMassRot keeps one of its two bracket pairs: `1.0f / ((1.0f / m_fMass) + ...)` and `1.0f / (1.0f / m_fMass + (... / m_fTurnMass))` both match. With neither, fRightOffset's DotProduct sums z, y where the original sums y, z (8 bytes). That isn't a locals count: 1-31 unused locals give 8-14 bytes with period 8, and none matches. Android's `1.0f / fMass` is 574 bytes off. |
| `CBike::ProcessControl` (6b9250) | 31 bytes | Without FAKEMATCH #2345's bracket in the static-frames test (Android's bare `CMaths::Sqr(fMoveSpeedLimit * CTimer::GetTimeStep())`), the `m_vecAveGroundNormal +=` z term at +1561 is the original's again. The two MagnitudeSqr() in that test give the node the bracket stood for. That leaves 6 bytes at +350e: `fSpeedMag = m_vecMoveSpeed.Magnitude()` (line 1743) sums its squares y, x, z where the original sums x, y, z. Its z square's temporary is tv6827 against main's tv6825, and its hash wraps past 16 bits (`... 103.0070` against `103.f8f0`), so the original has two fewer nodes between the static-frames test and line 1743 than our text has under A. No natural candidate found. |
| `CAutomobile::ProcessControl` (6b1880) | 18 bytes | `fFriction = m_fBrakePedal * pHandling->fBrakeDeceleration * CTimer::GetTimeStep();` loads its factors the other way round. pHandling is C2 address temporary tv3122 under A, against tv3120 on main, so its member ranks `(n mod 4) * 4000h + 8` = 8008h, above m_fBrakePedal's 098eh. It needs a temporary number of 0 mod 4 there: two nodes more or fewer before line 7991. Android's `GetBrakePedal()` is 26 bytes off. |
| `CTaskComplexWanderStandard::LookForChatPartners` (66fda0) | 440 bytes | The two virtual `GetTaskType()` calls of `...->GetTaskActive()->GetTaskType() == GetTaskType()` are made in the other order, `this`'s first. Then `this` loses `ebx` to the loop counter, and every register after that is off. No `commute` line differs between main and A. The allocator log shows the saved result (tv297/tv298) living across the second call. Android's `i++` at the loop's end is 371 bytes off. The DWARF's rows are ours (line-diff: 0 hunks). 12 to 31 more valued locals match, and 1-11 don't. |
| `GetControllerSettingTextKeyBoard` (52fe10) | 3 bytes (the parameters' registers) | Count-fragile on the one extra symbol. With `try-func.py --flags /FI<file of N externs>` (moves it by N+1) under A: N = 1, 3, 5, 7, 9 and 62 match, N = 0, 2, 4, 6, 8, 10 and 63 don't. |
| `CTaskSimpleFight::FightStrike` (6240b0) | 9 bytes (ebp/edi loads) | Count-fragile. The same sweep matches for N = 1 to 62, and only N = 0 and 63 fail, so it fails at A's count and the one after. |
| Stats `ConstructStatLine` (55a780), PedGroup `AllocateDefaultTasks` (5f8180) | 1 and 9 bytes | Pads, not tried. |

With the four natural changes above (6d6c00, 6e0050, 54a2c0's last branch, #2345's bracket) and one of 6d73b0's bracket
pairs, `try-func.py --all` under A gives `7 failed`: 52fe10, 6240b0, 66fda0, 6b1880, 6b9250 and the two pads.

**Try:** each bracket or local that these functions only need on main is a workaround for MagnitudeSqr's missing paren,
and comes off once the header is A. That's evidence for A on cl 13 as well as on VC10. But A needs the original's
node counts in 66fda0, 6b1880 and 6b9250, and its symbol count for 52fe10 and 6240b0, and neither the DWARF nor
Android's text shows where those differ from ours. Both 52fe10 and 6240b0 match with one more symbol ahead of them
than A gives (N = 1). The DWARF lists CVector members ours doesn't declare (FromDivide at 69, FromUnitCross at 84,
the members at 95-96 and Eq at 105), so that's where to look. Until then Vector.h stays as main has it. The changes
above are in the journal entry of the same time, to apply together with A.
