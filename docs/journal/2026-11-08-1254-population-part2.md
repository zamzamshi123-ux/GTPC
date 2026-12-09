# 2026-11-08: Population.cpp part 2, and pedplacement.cpp

**Done:** the rest of #245 after Almamu's #852: 26 more of Population.cpp's functions match, with
`PedCreationDistMultiplier` (#852's draft) among them, and the four `CPedPlacement` functions filed under it match in a new
`src/Game/Peds/pedplacement.cpp`. Four drafts: `TestSafeForRealObject` (7 bytes), `AddPedAtAttractor` (9 bytes), both a
commutative x87 load order; `ChooseCivilianOccupation` (its `-1`/`7` return goes branchless); `AddDeadPedInFrontOfCar`
(it inlines `CCamera::IsSphereVisible(const CVector &, float)`, which PC's Camera.h only declares). `AddToPopulation`
(4.6 KB) is left in asm.

**Learned:**
- Placeholders placed by Android's file order and their bodies or callers: `nullsub_411` is `Shutdown`, `sub_611560`
  `AddExistingPedInCar`, `nullsub_412`/`413` `MoveCarsAndPedsOutOfAbandonedZones` and `DealWithZoneChange`, `sub_612CD0`
  `AddDeadPedInFrontOfCar`, `sub_613D60` `PlaceCouple` (its copy is inlined into `AddToPopulation`), `sub_611F20`
  `CFollowLeaderOffSets::GetOffSet(int, int)` and `sub_615C70` `CPool<CPed, CCopPed>::GetNoOfFreeSpaces` (out-of-line
  inline copies), `616860`-`616a40` pedplacement.cpp's four functions.
- PC drops some of Android's code: no `m_bIsHospital = false` in `GeneratePedsAtStartOfGame`, no `VehicleList != -1` test
  in `ChooseCivilianOccupationForVehicle`; and adds some: `Update` returns early while `CReplay::Mode == 1`.
  `IsPopulationCheatActive` is an inline (Android's form); its out-of-line copy is streaming.cpp's `407410`.
- The usual fixes: no `== true` on bool results, comparison constants and operators as the asm has them (`> -1`, `< 33`,
  `<= 4`, `> 1`), cheat tests before ped-type tests, case blocks in the original's order (the cop types in `AddPedInCar`).
- `CAnimManager::ms_numAnimAssocDefinitions`'s bss label was `_animationStyleCount`, which the overlays' code uses as a
  global of its own: it got a second label with the Itanium name, and AnimManager.csv's alias points at it.
- Three symptoms (`docs/symptoms/2026-11-08-1254-*`): a default in an `else` sharing the final `ret`, an inline's if chain
  that also fixes its inlined callers, a retry loop with its count tested first.

**Decided:** `CCamera::IsSphereVisible(const CVector &, float)` stays declared only: Camera.h is contested and many matched
callers call the out-of-line copy, so `AddDeadPedInFrontOfCar` waits as a draft. `AddToPopulation` needs
`CTaskComplexWanderCriminal` (in #1035's TaskGoTo.h), `MI_TELLY` and `WASTELAND_CHEAT` (#1072), so it waits for those.

**Next:** `AddToPopulation` once #1035/#1072 land; the drafts' load orders if the commutative-order family gets a fix.
