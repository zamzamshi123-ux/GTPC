# 2026-11-07: CPedGroupMembership's queries and CPedGroups from source

**Done:** #56, 15 functions: the membership's Flush, GetLeader, GetMember, IsLeader, IsFollower, IsMember, both counts, and CPedGroups'
RegisterKillByPlayer, IsGroupLeader, GetPedsGroup, GetGroupId, IsInPlayersGroup, AreInSameGroup and RemoveGroup.

**Learned:** Android keeps an unused `bool b;` in IsFollower, and PC does use it: the result goes through it, with a `break`, which
is the `xor al, al` at the start. AddGroup and CleanUpForShutDown inline CPedGroup::Flush, while RemoveGroup jumps to it at sub_5fb790, so
Flush has to be an inline that one site declines.

**Next:** the rest of the chunk wasn't tried. The allocators' GetType and the task-allocator functions need CPedGroupDefaultTaskAllocator
and CTaskAllocator declared, CPedGroupIntelligence needs its members, and the file's sub_ functions follow Android's order, so most
can be named from where they sit. CPedGroupMembership::AddMember (sub_5f6ae0) has a loop Android doesn't.
