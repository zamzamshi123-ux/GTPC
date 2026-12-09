# 2026-11-11: DEGTORAD/RADTODEG sweep over the drafts left

**Done:** `DoRWStuffStartOfFrame_Horizon` (53d7a0, #161) matches: its `ViewWindow` initialiser bracketed whole. The
other drafts that write an angle conversion inline outside the areas other agents had (`CPlayerPed::ProcessAnimGroups`
6098f0 and `FindWeaponLockOnTarget` 60dc50, `CTaskSimpleSwim::ProcessControlInput` 688a90, `FireOneInstantHitRound`
73af00, `CWeaponEffects::Render` 742cf0, `CPed::PreRenderAfterTest` 5e65a0) don't move with DEGTORAD/RADTODEG's brackets.

**Learned:** where the macro's argument is a literal (`DEGTORAD(50.0f)`, `MAX(-80 deg, MIN(80 deg, x))`), cl folds the
whole conversion to one constant either way, so the macro can't matter there. Where the argument is a single variable
times the macro's constant (`speed * step * 180.0f / PI`, `cone * (PI / 360.0f)`), cl also folds `180 / PI` into one
`fmul`, and the brackets changed nothing in these drafts. Their differences are elsewhere (their comments say where).
`Interior_c::PlaceFurniture` and `PlaceObject` were left to the agent that had them, and `CWeapon::DoBulletImpact` to the
contributor who claimed it.

**Next:** the drafts' own comments list what's left in each.
