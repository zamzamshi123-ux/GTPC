# 2026-11-17: 5f8180's count window goes from one to six, from the DWARF's local order (dec8)

**Done.** `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) has its locals in libGTASA's declaration
order (`membership` and `pGroupIntelligence` first, PedGroup.cpp:541-547 (at a2897472a), as Android's text), where #1601
had put the counters first to reach its one-value window. With that order its window is buckets 0-5 of the constructor's
symbol number (shifts -7..-2 on bcf011a2f), so the rest moves the constructor there, all with text Android or the DWARF
has:

- PedGroup.cpp's includes are Android's list in Android's order (ModelIndices.h left out: ours names the two gang
  model ids otherwise, and the two externs stay). Constructor 42823 (7) -> 40369 (49). PedGroup.cpp's unit only.
- Events.h: Android's whole `eEventPriorityList` for our partial one (+70; PC's 53, 61, 63, 70, 71, 75 agree).
- VisibilityPlugins.h: `RenderAtomicList`, `RenderVehicleLowDetailCB_BigVehicle`, `RenderVehicleLowDetailAlphaCB_BigVehicle`
  at Android's places (+6).
- Radar.h: `GetBlipDifferenceToPlayer` (+2) and `TransformScreenSpaceToRadarPoint` (+3, defined in libGTASA).

Constructor at 40450 (2 mod 64). Window after, `/FI` sweep: shifts -2..+3 match, -8..-3 and +4..+8 don't. Those headers
reach EventHandler, Init_overlay, carctrl and train too (pad1's table: +6 to +14), and the full build matches.

**Learned.**
- The mechanism (symptom 2026-11-17-0148): in the DWARF's order `iNoOfPeds` takes the id of the first unused constant
  let go instead of the third last, so the constructor must go before the constants 5, 6, 7 rather than between 6 and
  7. Six is the ceiling for any source with these bytes, and the original's constructor was at 0-5, not 7. It can't be
  made count-independent: what's left is choosing where in the six it sits.
- Android's `if (j == iTalker)` gives `cmp ebx, [esp+1Ch]` where PC has `cmp [esp+1Ch], ebx`: PC's is
  `iTalker == j`, which stays.
- `CWeaponInfo::IsThrowWeapon` (dec7's in-class body) moves the constructor +3 (to 5, inside), but through WeaponInfo.h
  fails Camera's 519810, ControllerConfig's 52f110 and Stats' 55a210, so it isn't landed here.
- CPed's nullsub_367 as a member declared before `UpdateStatEnteringVehicle` (+2, to 4, inside) fails only Camera.cpp's
  519810 (`Process_Cam_TwoPlayer_InCarAndShooting`), whose unused constants include `TheCamera` (7232, bucket 0): Ped.h
  is ahead of Camera.h in Camera.cpp, so `TheCamera` goes to 7234, in bucket 2 with the constant 2. Not landed.

**Next.** Camera.cpp's unit is now what blocks Ped.h and WeaponInfo.h items: 519810 needs `TheCamera` at 0 mod 64
here (1 and 63 not measured), with the other Camera pins. CCam's own nullsubs (50e290-50e330, #2909's DWARF candidates)
are declared in Camera.h ahead of `TheCamera`, so a set of them as members could pay for nullsub_367 and
`IsThrowWeapon` in Camera.cpp; PedGroup has +3 of room for them.
