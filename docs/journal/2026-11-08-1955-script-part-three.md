# 2026-11-08: script.cpp part 3

**Done:** #57's `CRunningScript::ProcessCommands0To99` (465e60) and `CMissionCleanup::Process` (468560) match.
`ProcessCommands100To199` (466de0) and `ProcessCommands200To299` (469390) are drafts from Android's script.cpp.
`CStuckCarCheck::Process` stays #1116's draft.

**Left:** 100To199 has a 0x44-byte frame against 0x38 (IS_POINT_ON_SCREEN's CVector temporary gets a slot of its own) and
registers rotated from GET_CHAR_COORDINATES on, where the original copies the position once after the join and keeps x,
y and z in ecx, edx and eax. 200To299 has ebx and ebp the other way round in STORE_CAR_CHAR_IS_IN and
CREATE_CHAR_INSIDE_CAR, tails that cl merges and the original doesn't, and two flags the original pushes from ecx
without loading them. CStuckCarCheck::Process: the copy of FindNodeCoorsForScript's result is stored member by member,
where the original loads all three first; a CVector local built from the result gets the return value in place.

**Learned:** 0To99's tails came right from the float compares alone, far below them in the switch. ADD_SCORE uses the
pPlayer Android declares and never uses. Process's ped type loops are `<= PEDTYPE_MISSION8`. Process inlines
DoFadeScrewUpCheck, EnableAmbientCrime, ForceCinemaCam, DisableAllEntryExits and both cars checks' Init, and sets
`textBoxWidth` to 200, which Android doesn't. 100To199 and 200To299 are both partly rewritten by the crack (one
instruction each), so they'll be equivalent at best.

**Decided:** CCamera gets the two-player modes (0x45 to 0x4c) and m_bForceCinemaCam (0xcf0), CTaskComplexSequence
SetCanBeEmptied and Flush, TaskBasic.h CTaskComplexUseMobilePhone as #1031 declares it, PedGroup.h Android's
CPedGroupDefaultTaskAllocatorTypes. ADD_FLOAT_VAR_TO_FLOAT_VAR is a FAKEMATCH (#1118).

**Next:** 100To199's frame (what lets a temporary share a slot) and the GET_CHAR_COORDINATES copy; 200To299's register
swap first, as the symptom files say the first case that goes off decides the rest.
