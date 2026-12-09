# 2026-11-09: PedGroup.cpp's event handler, allocators and placers (#56)

**Done:** 41 functions matching: five of the six default allocators' `AllocateDefaultTasks`, `CPedGroup`'s `Teleport`,
`PlayerGaveCommand_Attack` (waiting on #927's labels before), `PlayerGaveCommand_Gather` (sub_5FAB60) and
`GetClosestGroupPed` (sub_5facd0), all 31 of `CGroupEventHandler`'s remaining functions but one, and
`CPedGroupPlacer::PlaceGroup` and `PlaceFormationGroup`. Five drafts: the Chat allocator, `ComputeResponseLeaderEnteredCar`,
`CPedGroups::Process`, `PlaceChatGroup` and `PlaceRandomGroup`.

**Learned:**
- The `sub_` responses map onto Android's by their callers: `ComputeEventResponseTasks` (5fc200) calls the 17 per-event
  responses, and those call the shared ones (flee 5fa130, kill threats 5fb590, stare 5f9bd0, and so on).
- PC returns the callees' allocators where Android drops them, and Damage/VehicleDamage pass `bDamageOriginator` true.
- PC's placers take the peds they placed away again when fewer than one was placed (a test against 1), test `AddGroup`'s
  result with `< 0`, and Chat/Random set the line-of-sight flags in an `if (ii == 0) ... else` rather than initialising
  them.
- Adding the `GROUP_COMMAND_*` enum to Events.h moved `CTrain::AddNearbyPedAsRandomPassenger`'s locals; see the symptom.

**Decided:** `CTaskGoToVehicleAndLean` moved unchanged from TaskGangs.cpp to TaskGangs.h, and TaskTypes.h gained
Android's other `TASK_GROUP_*` values at their explicit numbers. `IsKillTaskAppropriate` stays public, as #858 accepted
it, though Android has it protected with the rest. PedGroup.cpp gets its own minimal `CDecisionMakerTypes` enum, as
script*.cpp and PedIntelligence.cpp do. The template destructor of `CTaskComplexSeekEntity` is defined in the file, as
TaskGangs.cpp does, so ComputeResponseGather inlines it.

**Next:** the five drafts' comments say what differs. PlaceChatGroup and PlaceRandomGroup differ only in which copy of the
first `return false` cl keeps (18 bytes), the same thing AddEvent's draft describes. CPedGroups::Process needs
`IsPlayerOnAMission` to return a `Bool8`, which would change its decorated name in script.cpp and four alias files.
5f6570-5f6590 (out-of-line copies of three PedGroup getters nothing calls) and 5fd860/5fd890 (aim-offset getters of the
next file) stay in asm.
