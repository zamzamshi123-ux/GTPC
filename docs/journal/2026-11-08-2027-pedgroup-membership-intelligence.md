# 2026-11-08: CPedGroupMembership, CPedGroupIntelligence and the default task allocators from source

**Done:** #56, 78 functions: the rest of CPedGroupMembership (constructors, destructor, AddMember, AddFollower, both RemoveMembers,
SetLeader, Process, AppointNewLeader, RemoveAllFollowers, RemoveNFollowers, From, GetObjectForPedToHold), most of
CPedGroupIntelligence, CPedGroup's constructor, destructor, Flush, Process, RemoveAllFollowers, IsAnyoneUsingCar and the two
distance finders, CPedGroups' AddGroup, Init, CleanUpForShutDown and RemoveAllFollowersFromGroup,
CGroupEventHandler::IsKillTaskAppropriate, CPedGroupDefaultTaskAllocators::Get and the allocators' constructors, destructors
and GetTypes. AddEvent, ComputeScriptCommandTasks and CPedGroupIntelligence::Process are drafts.

**Learned:** 5fb990 is CPedGroupMembership's destructor and 5fb160 its Flush, the other way round from what #56's first pull
request recorded: CPedGroup's destructor funclet jumps to 5fb990, and the build stopped matching until they were swapped in
config/matched. PC's AddMember walks the player group's followers and ignores the result, probably an assert. Get's switch
has case 5 ahead of case 4. Most of Android's `== true` and `!= true` tests are plain truth tests here.

**Decided:** taskallocator.h is copied unchanged from #913's branch, so that the two pull requests add the same file. CPedTaskPair
is in PedGroup.h, as #913 has it. MI_GANG_SMOKE and MI_GANG_DRINK got second labels on `_miCjCiggy` and `_miCjBearBottle`,
and CPedIntelligence__initDefaultDecisionMaker one for RestorePedDecisionMakerType.

**Next:** PlayerGaveCommand_Attack matches in bytes but needs the Attack event's second labels, which #927 adds, so it waits for
that. The default allocators' AllocateDefaultTasks, Teleport, PlayerGaveCommand_Gather, CPedGroups::Process, CGroupEventHandler's
responses and CPedGroupPlacer weren't tried.
