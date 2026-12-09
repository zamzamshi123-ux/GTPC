# 2026-11-14: solo94, the C2 readings applied to the unclaimed game drafts

**Done:** claimed the drafts solo92 left (IsApproachable, RestoreStuffFromMem, ChooseCivilianOccupation,
CSkidmarks::Render, CalculateDriveAcceleration, DrawBlips, sub_45d060, ProcessLookAroundCam, CTaskSimpleFight::ProcessPed,
CRope::Update, sub_5d8590, CHud::DrawRadar) and two more (PreprocessHierarchy, FindWeaponLockOnTarget). Left the carctrl
pair (#27 is zsrv's in the common brief) and LookForTarget (zsrv's #2539 applied the cross-jump rule to it and found no
case order). Re-ranked the game drafts and read each one's hunks and notes against #2528's pick rule, the allocator,
operand-order and zero-compare readings. Two got measured notes:

- `CSkidmarks::Render` (720640): the three latch steps are a true tie at 5120, so block order decides; what the
  original needs is the vertex step emitted before aPoints' (or the last fstp's anti edge folded). All 24 orders of the
  first vertex's statements, the sums' operands swapped, two index spellings and 1-4 `* 1.0f` probes keep cl's order.
- `CVehicleModelInfo::PreprocessHierarchy` (4c8e60): the original's `cmp eax, ebp` after the id search is the
  zero-compare admission of a variable; pFrame holding assoc.pObject, for the test only (folded, same code), one later
  use (nine tried) or all of them, keeps `test eax, eax` (40 masked at best).

**Learned:** nothing new for docs/symptoms. The others' notes already hold every measurement these rules would have
suggested (their causes were all measured by earlier passes), and the scheduler and pool kits zsrv used are on
zsrv's machine (`/home/owner/.cache/gtasa-pc/ida/...`), not here, so the simulator couldn't be run on 45d060's region.

**Decided:** no code change; the drafts stay drafts, the notes say where each rule leaves them.

**Next:** 45d060 and 720640 want the loop optimiser's step order and C2's pointer-step fold read in C2 (neither is
logged); with the sched kit, 45d060's second region could be replayed for the node count that ties Right.z with tx.
