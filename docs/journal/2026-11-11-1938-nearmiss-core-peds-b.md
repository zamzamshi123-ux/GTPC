# 2026-11-11: near-miss drafts (Core, Peds, Weapons), second pass

**Done:** retried the Core/Peds/Weapons/Objects drafts scoring 0.90 to 0.95 on main ef19061b0. Matched
`CWeapon::DoDoomAiming` (73cdc0: the search range through a local, which also settles the HorizontalDist product order),
`CEntity::CreateEffects` (533790: RADTODEG's brackets) and `CWanted::Update` (562c90: `MAX(0, x)` clamp, and a flag of the
re-sorting loop's own). The others' comments list what was tried.

**Learned:** see the two symptom files of this time. In `CRenderer::ScanWorld` the place of the second ScanWorld call's
pushes follows the number of IL nodes in the stores before it: parentheses round the first six lines' product terms move
them (147 to 76 bytes, 36 when nested several deep), so the original has more nodes there, but no natural form found.

**Next:** FindWeaponLockOnTarget, GetIsLineOfSightClear, ComputeResponseLeaderEnteredCar and ChooseCivilianOccupation are
insensitive to parentheses and locals counts; they need a structural idea.
