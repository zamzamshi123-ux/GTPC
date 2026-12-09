# 2026-12-04: a dropped held object in the moving list is removed by CWorld::Process (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** SilentPatch's "fixed a crash that occurred when mashing the replay button near groups of gang members holding
items" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES`
in `CPed::DropEntityThatThisPedIsHolding` (Ped.cpp).

**Cause, in our source.** `DropEntityThatThisPedIsHolding(true)` drops the held object and, unless it's a mission
object, deletes it there and then. `CWorld::Process` walks `ms_listMovingEntityPtrs` reading each node's next before
calling `ProcessControl`, and `CPlayerPed::ProcessControl` handles gang recruiting, where a homie drops his cigarette
or bottle this way. When that object is in the moving list right after the player, its deletion frees the node the walk
has already read, and the walk continues through freed memory. Replays restore the world in bulk, so mashing the replay
button near gang members holding things lines this up.

**The change.** Under `#if defined(GTA_FIXES)`: an object in the moving list (`m_pMovingListNode` set) is flagged
`bRemoveFromWorld` instead, and `CWorld::Process`'s walk removes it when it reaches it
(`RemoveEntityInsteadOfProcessingIt`), as SilentPatch does. SilentPatch flags every such object; here one that isn't
in the moving list is deleted at once as before, since the walk can't hold its node, and nothing else would remove a
flagged object outside that list.

**Checked** headless (Linux port, i386, scratch probe on `scene-hook.patch`, not committed): the probe gives CJ a
cigarette (`CJ_CIGGY`, 1485), puts it in the moving list if it isn't, and 30 frames later calls
`DropEntityThatThisPedIsHolding(true)`. PC: the object is gone from the object pool at once. Fixed: it's still in the
pool, flagged and in the moving list, and three frames later it's gone. The crash itself wasn't reproduced (it needs
the object's node right after the player's during the walk).

**Next.** #5007's list.
