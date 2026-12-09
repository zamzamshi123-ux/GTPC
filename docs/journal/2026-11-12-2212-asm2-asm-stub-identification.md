# asm2: identifying asm-only stubs (Gangs.cpp to osw.cpp list)

**Done.** Went through `nearmiss/asmleft2.txt` (112 stubs) by emitter: the source of the matched functions around each
slot, not the unit functions.csv files it under. 23 now match, in four ways:

- Byte-identical copies our objects already emitted, missed by earlier sweeps because their units were busy then; named
  by aligning the object's order with the original's (CEventLeaderEnteredCarAsDriver::GetVehicle, CEventPlayerCommandTo-
  Group::GetCommandType, CPedGroupIntelligence::SetPedGroup, CPedList::~CPedList, CTask::GetParent,
  CTaskSimpleGoTo::GetMoveState, CWeapon::SetFirstPersonWeaponMode, CWeaponInfo::GetReloadAnim).
- Android's inline used where Android uses it: CPostEffects::EffectsOff (gamelogic), CTaskTimer::AddTime (TaskGoTo's
  wander scans), CPedIntelligence::IsPedStuckInAir /
  ClearPedStuckInAir / GetNumEventsInQueue, CEntity::SetTypePed (CPed's constructor), CPedIntelligence::GetCollisionScanner
  and CCollisionEventScanner::SetHitByCar (through the KillPedWithCar draft, now compiled outside NONMATCHING; Android
  reads m_collisionEventScanner directly, the original goes through GetCollisionScanner, whose copy is 5f0040),
  CAnimNameDescriptor::IsEmpty.
- A body changed to the original's: CPedIK::IsFlagSet and CPad::GetPedWalk as `? true : false`, the three Achieved*
  getters negated (symptom 2212), IsEmpty as `0 == strcmp` (symptom 2212).
- New header members are declarations with `inline` definitions in the .cpp that has the copy (asm1's symptom 2152).

**Count-fragile functions.** Even as declarations, every member added moved something: after merging #2075/#2076/#2078
this branch flipped 51b120, 5bd830, 49b6a0 and 6f8170 as well as the padded 55a780 and 5f8180. Five declarations had to
go to bring the unpadded ones back (checked with a variant script over Camera, Init_overlay, shopping and train), so two
identified copies are left out of this PR: CPed::IsWearingGoggles (479d10, script13.cpp's, Android's Ped.h inline) and
CPedIntelligence::GetPedDecisionMakerTypeInGroup (5feca0, Android's declaration, `return m_iDecisionMakerTypeInGroup;`).
Both matched before the merge. The Stats and PedGroup pads are re-tuned.

**Learned.** Friend declarations count in the symbol buckets (symptom 2212). Copies that main lands meanwhile can take a
name first: GetMaxNumPedsInRange (accepted here at 5f1360) went to 4893f0 in #2078, and SpeedFXManualSpeedForThisFrame
(700be0) and cbrSetDayNightBalanceParam (700c80) to #2076, so they were dropped; check for a symbol accepted twice
after every merge.

**Next.** Leads left in the release comments: 479d10 and 5feca0 above (need room in the count windows), 609dd0
CPlayerPed::MovementDisabledBecauseOfTargeting (the only bool stub between PedCanBeTargettedVehicleWise and
FindTargetPriority, where Android's file has it; its PlayerPed.h declaration flips 49b6a0 and 6f8170), 608f20
CWeaponInfo::GetAnimLoopEnd (only the gated ProcessPed draft uses it), 61c250 probably CTaskSimpleUseGun::
IsLineOfSightBlocked (needs m_bBlockedLOS as bool, which breaks CTaskSimpleGunControl::ProcessPed), and 5f6420 (asm1's
list) as CPedGroupMembership::SetPedGroup by the same object order as 5f6570.
