# A load hoisted above a test and a constant multiplied in each arm is a product per arm

Family: floats

**Symptom:** the original loads a value before a float test's branch and multiplies it by a different constant in each
arm (`fld [ms_fTimeStep]; fnstsw ax; test ah, 41h; jne; fmul [0.5]; jmp; fmul [0.3]`), where ours loads a constant in
each arm and multiplies after the join (Android's `if (...) f = 0.5f; else f = 0.3f; f = CTimer::GetTimeStep() * f;`).
`CAutomobile::PreRender` (6aab50), its buggy (424) and bandito (434, 568) rotor speeds.

**Try:** the product in each arm, `if (...) f = CTimer::GetTimeStep() * 0.5f; else f = CTimer::GetTimeStep() * 0.3f;`:
cl hoists the arms' common first load into the test's block. libGTASA backs it: each function's inlined `GetTimeStep`
is on the line after its test (7794, 7951), not on Android's later multiply. Both sites together took 6aab50 from 236 to
70 masked instructions. The same hoist shows a statement at the top of an arm: the tow truck's `fld fRotAngle` above
`if (m_pVehicleBeingTowed)`, then `fmul [-1.0]` stored back to fRotAngle's slot ahead of the hitch calls in that arm
and `fchs` in the other, came only from `fRotAngle *= -1.0f;` at the top of the towed arm (unbacked by the DWARF).
