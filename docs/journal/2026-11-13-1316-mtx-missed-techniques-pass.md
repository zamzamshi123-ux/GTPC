# 2026-11-13: missed-techniques pass over the candidate drafts (mtx)

**Done:** worked the candidate drafts that nearmiss/missed-techniques.md names and that were free (not claimed in the last
six hours, not in Camera.cpp or an open PR's unit). `CHeli::ProcessControl` (6c7050) matches, from 68 normalised
instructions off, by reading the original statement by statement: Android's `static float TWEAK_HELI_FIRE_PAUSE` for the
writable 0.15f at 8d33a4 (ch17's "is at both" lead), no `bFireSearchLightGun = false;` in the else arm (the flag is
already false there and cl never drops a store), Android's x-first sum for the light's distance and its `timer` local,
chained stores of the time (symptom 2026-11-13-1316), and `GetMoveSpeed()` for the target's speed, a getter-for-member
swap that turned the Interp products' operand order round (technique 3). Notes, without code changes, went on
`CShadows::RenderStoredShadows` (70a960), `CTaskComplexFollowNodeRoute::CalcGoToTaskType` (66ebe0),
`CAEVehicleAudioEntity::ProcessDummyJet` (501960), `CCover::Update` (6997e0), `CRope::Update` (557530),
`cTransmission::CalculateDriveAcceleration` (6d05e0) and `CPedGeometryAnalyser::GetIsLineOfSightClear` (5f5a30).

**Learned:** several of the brief's "direct leads" (5603d0, 54a2c0, 453690, 6de880, 56a490, 51c760, 51cc30) are the
technique file's evidence, already matching, not candidates. In 501960 the scheduler's cycle log shows the late store
needs 8 more height on its chain, more than one bracket node gives. In 6d05e0 the original keeps one fMult load per gear
branch where ours cross-jumps them into the join, so fMult's 1.0f isn't one statement after the chain. Android's
never-read locals given dead stores (5f5a30) don't move cl's numbers: cl drops them first.

**Next:** 6aab50 (DOZER_COL_ANGLEMULT) was held by tri3; the frame-model `original` candidates and the rest of section 1's
big drafts were claimed by others during this pass.
