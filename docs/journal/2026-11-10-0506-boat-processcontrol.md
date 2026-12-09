# 2026-11-10: CBoat::ProcessControl

**Done:** `CBoat::ProcessControl` (6f1770, #283) matches, from Android's source with PC's differences: no
`ReduceVehicleDamage`, the player's boat takes half the impulse once `CStats::GetPercentageProgress()` reaches 100, and the
fire's offsets are Android's less 1 in z, with 1 added after the switch. `FLYINGFISH_CHEAT` is 35 here (the byte the asm
reads is `m_aCheatsActive + 0x23`), added to cheat.h's enum; the full build still matched with it. Android's
`static const float SECOND_LOD_DISTANCE` is boat.cpp's 150.0 at 872188.

**Learned:** the order of the original's branches: `if (!bTakeLessDamage)` first, and `m_nHealth <= 0.0f` before
`OldHealth > 0.0f`; the abandoned case sets the steering, handbrake, brake and gas in that order; the rate of change is
`CPlane::PLANE_ROC_PROP_SPEED * 5.0f`, not `*=`; the engine speed's step is `(des - speed) * TimeStep * rate`; and
`ProcessControlInputs(pDriver->GetPedType())` pushes the whole int, where `m_nPedType` read directly gave a `movzx`. The
fire's position is in docs/symptoms.
