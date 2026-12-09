# 2026-12-02: group members wouldn't get into the player's car: CFileMgr handles above 2 GB (GTA_PORT, lx54, #4849)

Part of #4427. In the user's Linux port (i386, Vulkan on RADV), group members followed the player on foot but never got
into his car: Ryder in Cleaning the Hood, recruited Grove homies, Denise. Each walked up to the player's door and stopped
there, and stayed behind when the car drove off. They also didn't defend the player. lx51's headless runs from the
user's saves always boarded (#4849's comments), and so did lx54's from the user's latest save: leaving CJ's house
through the door, driving the van first, and recruiting an ambient homie instead of a spawned one.

**Ruled out on the way.** The pad: the user's `gta_sa.set` has PC's default joypad and keyboard bindings (group
forward/back on buttons 13/15, which the port gives to the D-pad, and on G/H). The port's D-pad and triggers rest
released, and the user saw the same with the keyboard and no pad attached. The frame rate: the same happened with the
frame limiter on. The save: the user's game failed straight after loading the save, which boarded here. The locale: the
user's game runs with `LC_ALL=C`.

**Found with a trace** (a scratch patch, not committed: `$GTASA_PORT_GROUP_TRACE` logged the group, each follower's
tasks and what `CPedGroupIntelligence::AddEvent` makes of `CEventLeaderEnteredCarAsDriver`). In the user's game the
decision maker's response was `TASK_NONE` ("will respond 0"), so the group never handed out
`CTaskComplexEnterCarAsPassengerWait`. The followers kept `CTaskComplexGangFollower`, whose target is the leader's
position, which is his door. A dump of the default group decision makers showed them **empty** (every choice -1), where
every `.grp` file has `1512, 100, 100, 100, 100, 1, 1` for that event, as in the runs here.

**Cause.** `CDecisionMakerTypesFileLoader::LoadDecisionMaker` tests the handle CFileMgr gives with `if (fileID <= 0)
return false;`. That handle is the `FILE *` as an `s_native`, a signed 32-bit integer on i386. PC's heap is below 2 GB,
but on 32-bit Linux a FILE can come from a malloc arena above it (the user's game has arenas at 0xc9xxxxxx). Such a
pointer is negative, so a file that opened is taken as missing and every `.ped` and `.grp` decision maker stays empty.
Run with `GLIBC_TUNABLES=glibc.malloc.mmap_threshold=0` (every allocation mmapped, high), the port logged
`LoadDecisionMaker(RANDOM.grp): handle 0xd6a28010 (taken as not opened)` and crashed later, in game state 7. The
crash is another of these tests failing (not looked into further). PC's code tests CFileMgr handles this way about a
dozen times (`<= 0` in text.cpp, fxLoad.cpp, AEPCBankLoader.cpp, jpeg.cpp; `> 0` in Init_overlay.cpp,
FileLoader_overlay.cpp, Frontend.cpp, Frontend_PC.cpp, ModelInfoAccel.cpp, AEPCTrackLoader.cpp; `< 0` in
WaterLevel.cpp). AEUserRadioTrackManager.cpp's two had been fixed for the ports one by one.

**Fix** (`GTA_PORT`, FileMgr.cpp): the ports' CFileMgr::OpenFile returns the FILE pointer shifted right one bit, and
Read, Write, Seek, ReadLine, CloseFile, GetTotalSize, Tell and GetErrorReadWrite shift it back. A FILE is at least
4-byte aligned, so nothing is lost; NULL stays 0 and every other pointer is positive, so all of PC's tests behave as on
PC with no change at the call sites. Nothing outside FileMgr.cpp casts a CFileMgr handle to a FILE (port code included:
the shader cache and `gta_sa.set` go through CFileMgr). The matching builds' macros are the old casts. Checked with the
same `mmap_threshold=0` run: the handles are positive (0x67b5b808), the decision makers load, no crash, and a recruited
homie boards the van.

**Next.** The user can check by playing as before: a recruited homie (or Ryder, Denise) should get into the car, and
group members should fight back when the player is attacked. The gang-strength display that the user missed while
recruiting isn't explained by this yet; if it's still missing, it gets its own issue.
