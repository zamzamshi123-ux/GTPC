# 2026-11-13: copies that were blocked on the symbol count, after #2109's reserve (rsv)

**Done.** `CEntity::SetTypeObject` (59f020) matches. Entity.h has it as Android does, in-class
(`{ m_info.nType = ENTITY_TYPE_OBJECT; }`), and `CObject::Init` calls it as Android does instead of
`SetType(ENTITY_TYPE_OBJECT)` (same bytes). Object.cpp emits the copy. The in-class inline costs 3 symbols in every unit
that includes Entity.h.

**Reserve used: 2 of #2109's 18 getters**, each swapped for the form Android writes at its call site (both were already
known to match, and still do):
- `CAnimBlendAssociation::IsUnknown800` -> `IsFlagSet(0x800)` (TaskCarAccessories.cpp). This one pays for SetTypeObject.
- `CPedIntelligence::GetEventGroup` -> `RemoveInvalidEvents(true)` / `ReorganiseEvents()` (TaskAnims.cpp). This one
  re-centres Camera.cpp, which main had left at 1 symbol of upward room.

PedGroup.cpp's pad goes from main's 29 to 32 (the one bucket moves by the GetEventGroup symbols). No other pad changes.

Headroom, `nsweep.py --others` at line 1 of each unit (up / down = symbols that can be added / removed ahead), both
measured on main a78b0af25 (for "main": this branch's changed sources checked out from main):

| function | main | this branch |
|---|---|---|
| 518500 CCam::ProcessArrestCamOne | 13 / 7 | 17 / 7 |
| 51b120 CCam::Process_DW_CamManCam | 4 / 38 | 8 / 34 |
| 51a740 CCam::Process_DW_HeliChaseCam | 1 / 11 | 5 / 7 |
| **Camera.cpp, all three** | **1 / 7** | **5 / 7** |
| 5f8180 PedGroup AllocateDefaultTasks | one bucket (pad 29) | one bucket (pad 32) |
| 55a780 CStats::ConstructStatLine (scattered) | 1 / 2 | 1 / 2 |
| 5bd830 cHandlingDataMgr::LoadHandlingData | 7 / 48 | 11 / 44 |
| 49b6a0 CShopping::LoadStats | 47 / 14 | 47 / 14 |
| 4c2610 CEventHandler::ComputePotentialPedCollideResponse | 27 / 27 | 30 / 24 |
| 6f8170 CTrain::AddNearbyPedAsRandomPassenger | 16 / 46 | 19 / 43 |

**Learned.** Main moved under this branch five times while it was being measured (#2118 Pad.h, #2125 and #2140
PedIntelligence.h/Ped.h/pathfind.h, #2146 WeaponInfo.h): Camera.cpp's upward room went 10 -> 0 -> 6 -> 1 with no help
from here. At one point three getters were dropped to keep Camera.cpp at 6 / 6, and one merge later the same three left
51a740 at 12 / 0. So the reserve is best spent at landing time against the main it lands on, one getter per 3 symbols,
and re-measured after every merge. Getters in PedIntelligence.h move Camera.cpp, PedGroup, EventHandler, train and
Init_overlay but not Stats.cpp or shopping.cpp (neither includes it), so they are the cheapest to swap when only
Camera.cpp needs room.

**Left:**
- 608f20 `CWeaponInfo::GetAnimLoopEnd`: matched on main meanwhile by #2146 (ProcessPed 62a380 matches, so its copy is
  emitted).
- 5feca0: no Android name, left.
- The other count-blocked leads in the brief (441420, 49d210, 4ce880/4ce8a0, 479d10, 609dd0, 61c250, 5f6420, 4b8600)
  are on main already, and the release comments on #36, #43, #73, #98 and #124 name no others.

**Next:** 16 reserve getters remain (13 minus IsUnknown800 in AnimBlendAssociation.h, 4 in WeaponInfo.h). The
WeaponInfo.h ones need TaskPlayer.cpp, which had an active claim. Helpers in this worktree: `build/rsv/sweepall.sh`
(all nine count-fragile functions) and `build/rsv/quick.sh` (one compile per unit).
