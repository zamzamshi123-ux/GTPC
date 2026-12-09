# 2026-12-04: the player's homies don't run off from the riot police helicopter in a mission (GTA_FIXES, from SilentPatch, spD, #5007)

**Done.** SilentPatch's "during riots, don't target the player group during missions" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CPlane::DoPlaneGenerationAndRemoval` (Planes.cpp). SilentPatch hooks 0x6CD545, the test of the victim's group's
`m_iGroupCreatedBy` there (0x6CD2F0), and jumps past both flee events (to 0x6CD7F4) for a mission group while the player
is on a mission.

**Cause, in our source.** While `CGameLogic::LaRiotsActiveHere()`, the plane generator makes a police Maverick (it also
makes one in a gang area, but only off a mission). Half the time it follows a ped from `CWorld::FindUnsuspectingTargetPed`
(a random character near the player) with its searchlight, and the ped is told to flee: a ped whose group isn't a
mission group gets a `TASK_GROUP_FLEE_THREAT` danger event through its group; otherwise a ped that isn't the player, a
mission character or a cop gets a `TASK_COMPLEX_SMART_FLEE_ENTITY` danger event of its own. The player's group is made a
mission group by `CPlayerPed`'s constructor, and recruited homies are random characters, so a homie picked as the
target got the second event, fled the helicopter on their own and left CJ's group, as players report in "Los
Desperados" and the other missions set during the riots.

**The change.** Under `#if defined(GTA_FIXES)`: the second branch also needs the ped to have no group or the player not
to be on a mission (a ped with a group reaches that branch only when it's a mission group), which is SilentPatch's
jump. The helicopter still follows the ped; off a mission, and for peds without a group, nothing changes.

**Checked.** The gates (matching build unchanged); `build.py --nonmatching --fixes` compiles the fix with cl 13.
