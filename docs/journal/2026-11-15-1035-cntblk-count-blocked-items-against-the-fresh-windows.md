# 2026-11-15: the items left blocked "by the count windows", against #2609's fresh maps (cntblk)

**Done.** Collected what src/ comments, #2103 and the open-chunk survey left out only for the symbol counts, measured
each one's shift per count-fragile unit with `il-dump.py` (the number of `CTaskComplexSequence`'s constructor for
PedGroup, `TheText`/`gHandShaker`/`gHCM`/"BUSTED" for Camera, the handling literals for Init_overlay, the .cpp's own
symbols elsewhere), and searched the combinations against the fresh windows (every map mod 64). Then each candidate was
checked with `try-func` on all nine units, and the result with the full build.

Shift of each change (Camera, Stats, Init_overlay, ControllerConfig, PedGroup, shopping, EventHandler, train, carctrl):

| change | CAM | ST | INI | CC | PG | SH | EH | TR | CAR | landed |
|---|---|---|---|---|---|---|---|---|---|---|
| WeaponInfo.h: our GetCanAim, GetAimWithArm, GetHeavy dropped | -9 | -9 | -9 | -9 | -9 | -9 | -9 | -9 | -9 | yes |
| Vehicle.h: Android's DoReverseLightEffect (6d56a0 matches) | +7 | +7 | +7 | 0 | +7 | +7 | +7 | +7 | +7 | yes |
| Placeable.h: Android's in-class GetNext (54e8c0) | +2 | +2 | +2 | +2 | +2 | +2 | +2 | +2 | +2 | yes |
| TaskPolice.h: the DWARF's CopInCar GetTargetPed/GetCopVehicle | +2 | 0 | 0 | 0 | 0 | 0 | +2 | 0 | 0 | yes |
| ControllerConfig.cpp: Android's win.h include, local copies dropped | 0 | 0 | 0 | +14 | 0 | 0 | 0 | 0 | 0 | yes |
| Camera.cpp: gAllowScriptedFixedCameraCollision at the DWARF's line 171 | gHCM +1 only | | | | | | | | | yes |
| PedIntelligence.h: Android's IsPedStuckInAir/ClearPedStuckInAir bodies | +4 | 0 | +4 | 0 | +4 | 0 | +4 | +4 | +4 | no |
| PedIntelligence.h: Android's GetTaskSecondarySay body | +2 | 0 | +2 | 0 | +2 | 0 | -1 | +2 | +2 | no |
| Pad.h: Android's SetUpAndDownInverted body | +2 | +2 | +2 | +2 | 0 | 0 | 0 | +2 | 0 | no |
| messages.h: MAX_NUM_BIG_MESSAGES | +2 | 0 | +2 | +2 | 0 | 0 | 0 | 0 | 0 | no |

Only the first three together net 0 in PedGroup with every other unit in its window (ControllerConfig at -7, the edge of
-7..-5). Camera's 518500 still failed: the shift isn't the same on both sides of its two critical symbols (see the
addition to symptom 2026-11-15-0845). TaskPolice.h's two DWARF declarations, which only Camera.cpp and
EventHandler.cpp read, put it back, and ControllerConfig.cpp's win.h include moves 52fe10 from -7 to +7, the middle of
-1..+17. Android writes `m_nFlags & WEAPONINFO_AIMWITHARM` at five of the dropped getters' sites, which doesn't match
there; `IsWeaponFlagSet` does (added to symptom 2026-11-08-1358).

**Decided.** Left blocked, with nothing left to pay PedGroup's count (the WeaponInfo.h getters were the last of our
own removable members ahead of `CTaskComplexSequence`): the PedIntelligence.h and Pad.h bodies and the BIG_MESSAGES enum
above, Pool.h's after-class GetSlot (+2 in every unit), the held DWARF declarations of #2523 (AnimBlendAssociation.h's
14, hud.h's sFilename, PED_MAX_ZOOM). The other #2103 placements (World.h's two lists, GetVehicleUpgradeArray,
VisibilityPlugins.h's two, GetOldMatrix, GetAnim2FireTime, GetBaseAttackRange, RetAxes, CompressedFloat.h's pair,
GetLastInList1, GetTempTaskEventResponse) have no body in Android's headers or the DWARF, so there is no backed form to
move them to. Camera.cpp's 509860-509890, 5098e0 and 50e290-50e3d0 aren't held by counts (their users are drafts, or
they have no identity).

**Next.** PedGroup can only take more header symbols ahead of TaskBasic.h:691 if as many come out, or 64 go in.
