# 2026-12-04: a car hit by another is damaged where it was hit (GTA_FIXES, from SilentPatch, spD, #5007)

**Done.** SilentPatch's "fixed car collisions - car you're hitting gets proper damage now" (SilentPatch for GTA SA,
MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CPhysical::SetDamagedPieceRecord` (Physical.cpp). SilentPatch hooks 0x5428EA, the load of the collision point's piece
type in that function (0x5428C0); #5007's list had it under `CAutomobile::VehicleDamage`, which reads the record.

**Cause, in our source.** `CCollision`'s tests fill a `CColPoint` with the first model's surface and piece in
`m_dataA` and the second's in `m_dataB` (`SetDataA(sphereA.m_data)`, `SetDataB(sphereB.m_data)`).
`CPhysical::ProcessCollisionSectorList` processes a collision from one entity's side and records it on both:
`SetDamagedPieceRecord(fImpulseMagnitudeA, pEntity, aColPoints[i], 1.0f)` for itself and
`pPhysical->SetDamagedPieceRecord(fImpulseMagnitudeB, this, aColPoints[i], -1.0f)` for the other one, the -1 turning
the normal round. The piece type was `colPoint.GetPieceTypeA()` in both, so the other entity got the first one's piece.
`CAutomobile::VehicleDamage` (its `fImpulse == 0` call, the collision's) damages by that piece: a bumper, the bonnet,
the boot, a door, a wing or the windscreen. So in a car-on-car crash both cars were damaged on the same part,
whichever part of the second one was hit.

**The change.** Under `#if defined(GTA_FIXES)`: a record with a negative `fReverseNormal` (the other entity's) takes
`GetPieceTypeB()`, as SilentPatch's hook picks offset 0x24 (`m_dataB.m_nPieceType`) over 0x21 (`m_dataA`'s) when that
argument isn't above 0. The first entity's record is unchanged. The record also goes to peds' collision events
(`CPedIntelligence`), which now get their own piece too, as with SilentPatch.

**Checked.** The gates (matching build unchanged); `build.py --nonmatching --fixes` compiles the fix with cl 13.
