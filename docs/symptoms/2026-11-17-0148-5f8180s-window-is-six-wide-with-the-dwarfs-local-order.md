# 5f8180's count window is six wide with the DWARF's local order, not one

Family: locals

**Symptom:** `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) matched at one symbol count in 64 (its
`CTaskComplexSequence` constructor at 7 mod 64), so any declaration added ahead of TaskBasic.h in PedGroup.cpp's unit
broke it (#2889/#2890's two CPlayerPed members, dec7's `IsThrowWeapon`). Its locals were declared counters first
(`pedSlots`, `iNoOfPeds`, `i`, then `membership`, `pGroupIntelligence`), since #1601, where libGTASA's DWARF has
`membership` at PedGroup.cpp:541, `pGroupIntelligence` 542, `pedSlots` 545, `iNoOfPeds` 546, `i` 547, as Android's text
does.

**What it is** (logging compiler, both orders): the decisive pair is still `iNoOfPeds` against `pPedGroup` (the higher
first-pass live-range id is reloaded second), and their ids still come off the free list of unused constant temporaries
(5, 6, 7 with ids 6, 7, 8, the constructor's address with 10, -1 with 26; 11-15-1541). What the local order changes is
which pops they get. Counters first: `pPed`, `pPedGroup`, `iNoOfPeds` take the last three let go, so the constructor has
to be let go between 6 and 7: bucket 7 only. In the DWARF's order `iNoOfPeds` takes the FIRST one let go (two other
ranges pop in between), and `pPedGroup` still the second last, so the constructor has to go before constant 5: buckets
0-5. A 64-shift `/FI` sweep of the DWARF order on bcf011a2f matched at shifts -7..-2 exactly (constructor at 0..5), and
again at +14..+19 after the include change below, as predicted.

Six is the most any source with the original's bytes can have: constants 5, 6 and 7 are the unrolled first loop's and
always there, and nothing else in the function is an unused symbol. So the original's constructor was in buckets 0-5,
not at 7.

**Where it went:** Android's PedGroup.cpp include list in its order (Events.h first; ModelIndices.h left out) put the
constructor at 49; libGTASA-declared members ahead of it then brought it to 2 (40450): Android's whole
`eEventPriorityList` in Events.h (+70), VisibilityPlugins.h's `RenderAtomicList`, `RenderVehicleLowDetailCB_BigVehicle`
and `RenderVehicleLowDetailAlphaCB_BigVehicle` (+6), Radar.h's `GetBlipDifferenceToPlayer` (+2) and
`TransformScreenSpaceToRadarPoint` (+3; libGTASA defines it). None of those headers is in Camera.cpp's, Stats.cpp's or
ControllerConfig.cpp's unit. Sweep after: -2..+3.

**Try:** for a count-fragile function whose locals aren't in the DWARF's declaration order, put them there first and
sweep again: the window's place and width follow which pops the decisive ranges get.

**Not yet:** `CWeaponInfo::IsThrowWeapon` (+3 for PedGroup, to 5, which still fits) fails Camera.cpp's 519810
(`Process_Cam_TwoPlayer_InCarAndShooting`), ControllerConfig's 52f110 and Stats' 55a210 through WeaponInfo.h. CPed's
nullsub_367 as a member (`void nullsub_367(int32);` before `UpdateStatEnteringVehicle`, +2 for PedGroup, to 4, fits)
fails 519810 alone: its unused constants include `TheCamera` (7232, bucket 0 here), and Ped.h's +2 puts it at 2 with the
constant 2.
