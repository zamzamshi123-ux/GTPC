# 2026-11-17: s1b, 6513a0's pick order through one blend statement; 457410 untouched

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) stays a draft, 101 -> 54 in the `try-func --diff` sequence
count (rank-drafts: 24), with two invented parts marked in the source: the two `vecOffset.z = m_fGroundZCoord + fZBlend
* (...)` copies as one statement (Android's DWARF-only bBlendUpToGround set in both arms and tested once, threaded to a
goto's bytes), which takes pAnim off the colour list before tv1778 and gives the original's registers; and vecRoadHeight
initialised from vecOffset's fields, which gives vecOffset's slot back the frame references the join took. CPickup::Update
(457410) was claimed and released unchanged (521 sequence count, no lever of tonight's list in reach).

**Learned:** s1's lead (a) was the wrong end: the ebx charge at tv1778's pick is constants 0 and 2 (bytes through the EH
state's byte stores, which the original has as well) and bIsUpsideDown, so it can't go; the original colours pAnim first
and that same charge sends pAnim to ebp. A vector initialised from another's fields adds frame references
([symptom](../symptoms/2026-11-17-0517-a-vector-initialised-from-anothers-fields-adds-frame-references-to-the-source.md)).

**Next:** a codeless frame reference for vecOffset or vecDiff that keeps vecOffset's fields forwarded (the scratch turn
before the GetPositionToOpenCarDoor calls), the gravity else arm's GetPosition() pointer that takes ecx by a second-round
preference, and fSidePos's DotProduct order.
