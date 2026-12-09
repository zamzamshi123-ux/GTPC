# 2026-11-14: Process_M16_1stPerson out of NONMATCHING with no pad, paid for with two invented getters (padtune)

**Done**

- `CCam::Process_M16_1stPerson` (5105c0) is accepted. The matching build now has what it needs:
  - CCam's four bump statics in Android's place and order, after `m_nCamBumpedTime`. `CAM_BUMPED_SWING_PERIOD` moved
    there from after `Process_Cam_TwoPlayer_InCarAndShooting`.
  - Pad.h's `GetAmountWheelMoved`, in Android's order after `GetMsWheelBackward`.
  - Camera.cpp's M16 block, with its three includes where #2481 left them.
- Two of WeaponInfo.h's invented reserve getters (#2109), `GetOnlyFreeAim` and `GetFirstPerson`, pay for them. Their
  call sites now use Android's `IsWeaponFlagSet(WEAPONINFO_...)`: TaskPlayer.cpp x3, PlayerPed.cpp x1.
- No pad is added or changed. On main b57f109a7 (no pads left anywhere) every count-fragile function still matches.

**Learned**

- How the trade nets out depends on which headers each unit includes. The statics cost what two getters free, so units
  that don't include Pad.h are exactly where main has them: PedGroup, EventHandler, shopping and train. Units that do
  include it (Camera.cpp, Stats.cpp, Init_overlay.cpp, ControllerConfig.cpp) are 3 up, because of Pad.h's getter.
- Other getter counts fail:
  - One getter: PedGroup's single bucket is off by 3.
  - Three getters: PedGroup is off by 3 the other way, which a pad would have to cover.
  - Two getters, but reading `CPad::NewMouseControllerState.m_fWheelMoved` directly instead of declaring the getter:
    M16 itself changes (the inline's temporaries count) and 51b120 flips.
  So two getters plus Android's getter is the only combination that keeps every function with no pad.
- `CPlayerPed::MakeChangesForNewWeapon` (60b460) needs `IsWeaponFlagSet(WEAPONINFO_ONLYFREEAIM)`. Android writes
  `!(m_nFlags & WEAPONINFO_ONLYFREEAIM)` at that site, but that form swaps ecx and edx at +83.
- The M16 block's own symbols come after gHandShaker and gHCM, so they move only ProcessArrestCamOne's "BUSTED" string.
  Its downward room went from 40 to 5.
- The pads I tuned along the way (Stats, Init, CameraPadN, PedGroup) all went away as main dropped its pads during the
  session; none is left in this branch.

**Headroom** (up / down, `nsweep.py` at line 1 of each unit), main b57f109a7 vs this branch:

| function | main | branch |
|---|---|---|
| 518500 CCam::ProcessArrestCamOne | 9 / 40 | 6 / 5 |
| 51b120 CCam::Process_DW_CamManCam | 25 / 17 | 22 / 20 |
| 51a740 CCam::Process_DW_HeliChaseCam (also at gHCM) | 6 / 6 | 3 / 9 |
| 5f8180 PedGroup AllocateDefaultTasks | one bucket | one bucket |
| 55a780 CStats::ConstructStatLine (scattered) | 3 / 2 | 0 / 5 |
| 5bd830 cHandlingDataMgr::LoadHandlingData | 4 / 42 | 1 / 45 |
| 52fe10 CControllerConfigManager::GetControllerSettingTextKeyBoard | 10 / 8 | 7 / 11 |
| 49b6a0 CShopping::LoadStats (2 bad counts) | 0 / 61 | 0 / 61 |
| 4c2610 (4c27d4) ComputePotentialPedCollideResponse | 44 / 10 | 44 / 10 |
| 6f8170 CTrain::AddNearbyPedAsRandomPassenger | 51 / 11 | 51 / 11 |

**Next**

- Five invented getters are left: WeaponInfo.h's `GetCanAim` and `GetHeavy`, and CAnimBlendAssociation's
  `IsPartial`, `IsMovement` and `IsFacial`. The tightest limits are now 51a740's 3 up, 518500's 5 down and
  LoadHandlingData's 1 up. ConstructStatLine's 0 up is a single bad count; the next count up matches again.
- 52fe10 belongs in the count-fragile scripts (quick.sh / sweepall.sh).
