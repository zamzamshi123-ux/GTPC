# 2026-11-07: CPlayerPed from source, the small and medium functions

**Done:** #243, 46 functions matched and FindTargetPriority as a draft. PC differs from Android in a few places, and the asm won:
EvaluateTarget has no screen test and no Max, HandlePlayerBreath has no IsAlive, PedCanBeTargettedVehicleWise isn't `return true`, the
destructor keeps the group when a PC-only flag is set (bit 117, which the constructor sets from bForReplay), and the mouse's
`CCamera::m_bUseMouse3rdPerson` stands where Android asks CHID. CPlayerPedData is declared as far as 0x84, and the cheat in
HandlePlayerBreath is index 62, SCUBA_CHEAT, where Android's source has a literal 70.

**Learned:** see the symptoms of this time. CPlayerPed is 0x7a4 bytes, from SetupPlayerPed's `new`. The file's Evaluate and
Find functions have most of their differences from Android in how a comparison is written (`MIN(1.0f, x)`, `<=` for a `jp`).
FinishedPlayingScannerDialogue swapped its registers with this pull request's header changes, so it carries #807's hunk unchanged.

**Decided:** CObject__isTargetable became CObject::CanBeTargetted in asm, and max_0 got a second label, rather than a name the
source would have to copy.

**Next:** the constructor, SetInitialState, TellGroupToStartFollowingPlayer and SetupPlayerPed need CEventPlayerCommandToGroup and
its Attack and Gather classes declared, whose vtable labels (`CEventPlayerCommand__*`) don't agree with Android's names, so each
needs a second label. sub_60a110 (MakeGroupRespondToPlayerTakingDamage) needs CEventGroupEvent. The big ones weren't tried:
ProcessControl, SetRealMoveAnim, ProcessAnimGroups, ProcessWeaponSwitch, the two lock-on finders, GetMovingSpeed (ControlButtonSprint),
Compute3rdPersonMouseTarget, DrawTriangleForMouseRecruitPed, KeepAreaAroundPlayerClear and MakeThisPedJoinOurGroup.
