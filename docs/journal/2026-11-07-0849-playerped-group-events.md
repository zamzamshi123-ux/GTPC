# 2026-11-07: CPlayerPed's constructor, group functions and the event inlines around them

**Done:** #243, with Events.h on main: the constructor, SetupPlayerPed, SetInitialState, ControlButtonSprint (`CPlayerPed__GetMovingSpeed`),
TellGroupToStartFollowingPlayer, MakeGroupRespondToPlayerTakingDamage (sub_60a110), MakeThisPedJoinOurGroup, ProcessGroupBehaviour and
CCheat::IsRecruitCheatActive (609380). The file's event inlines came with them: every out-of-line function of
CEventNewGangMember, CEventDontJoinPlayerGroup and CEventPlayerCommandToGroupGather, and of the Attack class at 5f6340, which
functions.csv puts under other units.

**Learned:** PC's ProcessGroupBehaviour isn't Android's: it acts when the button is released, on the time it was held, with no member
loop, and the back button can recruit too. ControlButtonSprint has no vehicle or walk test. CPlayerPedData is 0xac bytes, so
CPlayerInfo now holds one. `m_nHealth` and `m_nMaxHealth` are assigned the other way round from Android. See this time's symptoms.

**Decided:** CTaskSimplePlayerOnFoot and CTaskComplexBeInGroup are declared in PlayerPed.cpp as far as it needs, as neither header exists
here yet. The Attack class's inlines are accepted from PlayerPed.cpp, though the original's copies sit in PedGroup.cpp's range.

**Next:** FindTargetPriority stays a draft. ProcessControl, SetRealMoveAnim, ProcessAnimGroups, ProcessWeaponSwitch, the two lock-on finders,
Compute3rdPersonMouseTarget, DrawTriangleForMouseRecruitPed and KeepAreaAroundPlayerClear weren't tried here.
