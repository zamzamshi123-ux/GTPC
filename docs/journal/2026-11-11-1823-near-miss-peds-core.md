# 2026-11-11: near-miss drafts in Peds, Weapons, Core and Objects

**Done:** went through the 21 closest drafts of report.py's fuzzy list for Peds, Weapons, Core, Objects and their
neighbours. Matching now: `BoneNode_c::EulerToQuat` (6171f0, parentheses round each `DEGTORAD`),
`CInterestingEvents::ScanForNearbyEntities` (605a30, parentheses round iLeft's `Floor` argument) and
`_rwD3D9RasterConvertToNonPalettized` (4cd250, the depth test as an if of its own). Closer: `CPedGroupIntelligence::Process`
(5fc4a0, 11 bytes to 2, the base events in locals) and `CPed::PreRenderAfterTest` (5e65a0, 26 to 24, literals for two
const locals). The rest kept their bytes; each draft's comment says what was tried.

**Learned:** the call-argument parentheses search (`helpers/c181/pg.py`) reaches into macro calls, and two of the three
matches were parentheses a few statements away from the difference. `const float` locals count in the valued-locals
count. Writing a shared fallback call in both arms lets cl merge them and hoist the argument load above the branch.

**Next:** `CPlayerPed::ProcessAnimGroups` (1 byte, base/index), `DoTankDoomAiming` (one fstp across the loop header) and
the resync jump left in `CPedGroupIntelligence::Process` are the closest left.
