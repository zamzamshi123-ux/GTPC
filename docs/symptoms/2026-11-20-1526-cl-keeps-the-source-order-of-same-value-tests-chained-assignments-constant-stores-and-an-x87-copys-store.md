# cl keeps the source order of same-value tests, chained assignments, constant stores and an x87 copy's store

Family: order

**Symptom:** libGTASA's columns show another order of two operands than ours (a test's two names, a chained
assignment's targets, two stores), clang's code is the same either way, and Android's order is 1-2 bytes off under cl.

**Try:** keep PC's order. cl 13 doesn't reorder these, so the bytes fix the order and the rows can't; each of these
was measured with a whole-file try-func and is listed as cl-needs-ours on #3403 where libGTASA's order differs:

- **`a != X && a != Y` and `a == X || a == Y` on one value** (lhd #3594, nst #3602): the compares come in source
  order. Android's `!= STATUS_SIMPLE && != STATUS_PHYSICS` in `CIplStore::LoadIpls` (405170), `!= PED_DIE &&
  != PED_DEAD` in `CGangWars::AttackWaveOvercome` (445b30) and `== QUADBIKE || == BIKE` in
  `CVehicle::AddSingleWheelParticles` (6de880) are 2 bytes each against ours, the other way round. In
  `CAEWeaponAudioEntity::PlayMiniGunFireSounds` (5047c0) `== AMMO || == FIRE` matched and `== FIRE || == AMMO` was 2
  bytes off. The first two rest on a one-character column, which an `if(` would explain too.
- **Two sides of `==`**: `bWaterInInterior == bInInterior` in `CWaterLevel::MarkQuadsAndPolysToBeRendered` (6e5810)
  is 1 byte off at each of its two sites; ours has `bInInterior == bWaterInInterior`.
- **Chained assignments** (lhd): the store order follows the chain. `CTaskSimpleJetPack`'s constructor (67b4e0) has
  `m_nThrustFwd = m_nThrustStop = 0;` and `m_pFxSysR = m_pFxSysL = NULL;`; libGTASA's `=` columns (15 and 12
  characters earlier) put the shorter name first, which is 2 bytes each at +77. `CHeli::CHeli` (6c4190) likewise.
  That reading was wrong: those columns are line starts, and both originals had one store a line. rct2 (#3829) landed
  that form with the same bytes
  ([11-22-2018](2026-11-22-2018-a-merged-chained-stores-row-column-sits-on-one-members-equals-so-the-rows-tell-a-chain-from-one-store-a-line.md)).
  A chain's own order still follows the stores.
- **Constant stores to locals** (unp #3601): `Interior_c::Lounge_AddTV` (597240), wallId 1's arm,
  `posX = 0.5f; posXVid = 0.5f; posY = 0.5f; posYVid = 1.5f;` (ours) against Android's posY before posXVid swaps
  the `[esp+18]`/`[esp+24]` stores.
- **A copy's x87 store**: in the same function's wallId 3 arm, moving `posXVid = posX;` changes the x87 sequence.
  With arms 1 and 3 in Android's order, 172 bytes differ. Arm 1 has no rows and arm 3's are consecutive (376/377), so
  the original's order there isn't shown either way.

[11-13-0354](2026-11-13-0354-equal-priority-stores-issue-in-source-order.md) is the scheduler's side of the stores.
A float `t.x + (a - b)` against `a - b + t.x` was free in `CPlaceable::TransformPoint` (54ec80, lhd): the x87 operand
order didn't change, so not every operand order is fixed.
