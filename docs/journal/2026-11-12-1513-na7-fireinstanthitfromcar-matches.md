# 2026-11-12: FireInstantHitFromCar matches, GetFrontSeatPosn with an if (na7)

**Done:** `CWeapon::FireInstantHitFromCar` (73ec40, Weapon.cpp, #39) matches. It had been 4 bytes off for several
passes, in one sum whose operands cl loaded the other way round from the original (the front seat's y before the
bounding box's) whatever the source order. A scratch file showed the order follows the form of the inline the seat
comes from: Android's `?:` in `CVehicleModelInfo::GetFrontSeatPosn` loads the seat first, an `if` and two returns
loads the box first. VehicleModelInfo.h now has the `if`.

That header change flips `CStats::ConstructStatLine` (55a780), the Stats.cpp pad (#1259): `build.py` doesn't match on
this branch until the maintainer re-tunes it. Nothing else flips (`try-func.py --all`: 1 failed, that one).

**Decided:** no FAKEMATCH. The `if` reads no less natural than the `?:`, and the binary is the evidence for it. It
differs from Android's source, so the PR says so.

**Learned:** docs/symptoms/2026-11-12-1513. The form of an inline (`?:` against `if`/`return`) decides the operand
order of a float sum that uses it, where reordering the sum itself can't.
