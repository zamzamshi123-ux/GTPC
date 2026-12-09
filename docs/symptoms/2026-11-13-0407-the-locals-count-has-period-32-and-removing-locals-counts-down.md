# The locals count has period 32, removing a local counts down, and a class temporary counts 18

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** the valued-locals tie of 2026-11-12-1540 (x87 operand order that follows the number of a function's valued
locals), where probes of 1 to 8 dead locals don't match. `CPhysical::ApplyCollision(CPhysical *)` (548680): 12
instructions, the x term of three `DotProduct(m_vecMoveSpeed, normal)` and one `MagnitudeSqr` sum.

**Try:** sweep `int zzN = 0;` from 0 to 70 and read each difference's own pattern, not only where everything matches.
There the three dot products are right at 2 mod 8, the `MagnitudeSqr` sum is wrong at 0 to 5 mod 32, another dot
product's y and z terms turn round at 5 to 16 mod 32, and the whole frame moves at 21 mod 32, so it matches at 18, 26,
34, 50, 58 and 66. The count is the function's total (the probes at the top, before the first branch or inside the
last branch give the same), and it goes down as well as up: one `CObject *pObject` for a block instead of Android's two
gives the pattern of 31, a shared `fSpeedAlongNormal` as well that of 30, and two locals Android declares and never
uses, given a value (`TurnMassA`, `TurnMassB`), that of 2. So a window at N also means 32 - N fewer locals. Class
objects count differently: a default-constructed `CVector vecDead;` counts 2, and a dead `CVector(0.0f, 0.0f, 0.0f);`
temporary acts as 18 (alone it matches, and with the two `TurnMass` locals valued it gives the pattern of 20), but only
placed between `vecCOMb`'s declaration and the first dot product it affects: before `vecCOMa`, or after that dot
product, it gives orders no count of ints does. Inline getters returning
a reference count nothing (`colPoint.m_vecPosition` for 16 `GetPosition()` calls: the same at every N). Nothing says
which locals the original had, so the pad that matches is a FAKEMATCH (#2116).
