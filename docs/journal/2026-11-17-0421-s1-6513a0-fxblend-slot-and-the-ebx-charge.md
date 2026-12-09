# 2026-11-17: s1, 6513a0's fXBlend slot and the ebx charge; 457410 untouched

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) stays a draft, but its PULLOUT and CLOSE_OUTSIDE labels
are now two arms with the same body (invented, marked in the source): fXBlend gets the original's frame slot and the
copies after GetPositionToOpenCarDoor follow (`try-func --diff` sequence count 143 -> 101). CPickup::Update (457410)
was claimed and released with no change: no lever of tonight's list fitted in the time left.

**Learned:** the frame counts references before the cross-jumper merges identical arms
([symptom](../symptoms/2026-11-17-0421-a-case-arm-written-twice-adds-frame-references-the-cross-jumper-removes.md)). The
pAnim/tv1778 swap isn't only a priority tie: at tv1778's pick ebx is charged 2000 by byte ranges whose only register is
ebx ([symptom](../symptoms/2026-11-17-0421-a-pick-charges-ebx-for-byte-ranges-live-across-calls.md)).

**Next:** 6513a0: find what in the original leaves ebx uncharged at tv1778's pick (bIsUpsideDown's weight, the
byte-stored constants 0/2/4 and the EH state stores); then the DotProduct order and the GetPosition().z load.
