# 2026-11-14: Process_M16_1stPerson after merging main: gHCM back in its window (padtune, #2522 update)

**Done**

- Merged main f70c5b6c0 (after #2498, #2521, #2523 and #2525) into #2522 rather than rebasing, as our process says.
- On the merged tree only `Process_DW_HeliChaseCam` (51a740) failed: 4 bytes at file offset 0x119f70, in both exes,
  as the maintainer found. il-dump put Camera.cpp's four critical symbols at TheText 62, gHandShaker 47, gHCM 22 and
  "BUSTED" 43. gHCM's window is 7-19 (symptom 2026-11-14-2140). Main alone has gHCM at 19, the top of that window,
  after #2498's +6, so the PR's net +3 in Camera.cpp's headers (Camera.h +6, Pad.h +3, WeaponInfo.h -6) pushed it out.
- Fix: the four `BOAT_UNDERWATER_CAM_*` definitions and the `gAllowScriptedFixedCameraCollision` extern moved from
  ahead of `CHeliCamSettings` to just ahead of `CCam::Process_Fixed`, their first user. That takes gHCM from 22 to 17
  and leaves TheText, gHandShaker and BUSTED where they were. It's tagged `FAKEMATCH (#2103)`: the BOAT_ ones now sit
  next to their function, but Android declares `gAllowScriptedFixedCameraCollision` with its top-of-file declarations
  (its Camera.cpp:136), so that one's place was chosen for the count.

**Learned**

- Nothing more natural was found:
  - Header placement can't help, because every header symbol comes before TheText and moves all four symbols together.
  - The only uniform header change that fits is -3 to -15 for Camera.cpp, with PedGroup.cpp unchanged. 5f8180 matches
    at exactly one count. Dropping WeaponInfo.h's `GetHeavy` for Android's `IsWeaponFlagSet(WEAPONINFO_HEAVY)` (three
    TaskPlayer.cpp sites) fixes Camera but flips 5f8180, because PedGroup.cpp includes WeaponInfo.h.
  - Among the headers Camera.cpp includes and PedGroup.cpp doesn't, the only inlines Android lacks are Pad.h's
    `LeftShockJustDown` and `CircleJustDown` and weather.h's `sub_72A460`. All three are used, so none of them is a
    reserve getter that could pay for the change.
- TheText is at 62. One more header symbol ahead of it puts it at 63, where ProcessArrestCamOne needs BUSTED at 0 or
  63, so Camera.cpp has no room left for header additions (518500's "up" below).

**Headroom** (up / down, `nsweep.py` at line 1 of each unit, on dd34524df):

| function | up / down | matches at N (N = 64 - k removes k) |
|---|---|---|
| 518500 CCam::ProcessArrestCamOne | 0 / 35 | 0, 2, 13-19, 21, 29-64 |
| 51b120 CCam::Process_DW_CamManCam | 16 / 26 | 0-16, 38-64 |
| 51a740 CCam::Process_DW_HeliChaseCam | 2 / 10 | 0-2, 17-24, 47-49, 54-64 |
| 51a740, swept just ahead of gHCM's class | 2 / 10 | 0-2, 47-49, 54-64 |
| 5105c0 CCam::Process_M16_1stPerson | all | 0-64 |
| 5f8180 PedGroup AllocateDefaultTasks | 0 / 0 | 0 only (one bucket, as on main) |
| 55a780 CStats::ConstructStatLine | 1 / 0 | scattered; 62 and 64 match, 63 doesn't |
| 5bd830 cHandlingDataMgr::LoadHandlingData | 0 / 0 | 0 and 16-62 (1 down fails, 2-48 down match) |
| 52fe10 CControllerConfigManager::GetControllerSettingTextKeyBoard | 7 / 11 | 0-7, even 10-22, 24-36, 41-42, 47-49, 53-64 |
| 49b6a0 CShopping::LoadStats | 61 / 0 | 0-61, 64 (two bad counts) |
| 4c2610 (4c27d4) CEventHandler::ComputePotentialPedCollideResponse | 42 / 12 | 0-42, 52-64 |
| 6f8170 CTrain::AddNearbyPedAsRandomPassenger | 48 / 14 | 0-48, 50-64 |

**Next**

- The next PR that adds a header symbol to Camera.cpp has to free one first. The reserve left is WeaponInfo.h's
  `GetCanAim` and `GetHeavy` and AnimBlendAssociation.h's `IsPartial`, `IsMovement` and `IsFacial`. Each is 3
  symbols, and PedGroup's single count has to be kept.
