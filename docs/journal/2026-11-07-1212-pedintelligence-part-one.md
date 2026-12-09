# PedIntelligence, part one

Took 55 of the 212 functions of #55 (`Game/Peds/PedIntelligence.cpp`), every one from `5ff9d0` to `6018e0` but
`CEntityScanner::ScanForEntitiesInRange`, `sub_5fffd0`, `sub_600180`, `sub_6002f0` and `sub_6008a0`, and all 55 match:
the entity, vehicle, ped and object scanners, `CAttractorScanner`'s destructor and `Clear`, the empty and one-line
scanner functions, `CDecision` and `CDecisionSimple`, `CDecisionMakerTypes::LoadEventIndices`, the two DM name getters,
`CEventScanner`'s destructor and `Clear`, and `CPedIntelligence` from `SetPedDecisionMakerType` to `SetEffectInUse`,
`ClearTasks` and `FlushImmediately` among them.

What was decided:

- `CPedIntelligence`'s members are declared up to `m_eventScanner` (0x18c), with `CEntityScanner` and its three
  subclasses, `CAttractorScanner`, `CPedAcquaintanceScanner` and `CEventScanner` as the constructor at `607140` lays them
  out. PC's `CMentalState` is 0x18 bytes, so `CEventScanner` starts at 0x18c, not where Android's sizes put it.
- `CDecision`, `CDecisionSimple`, `CDecisionMaker`, `CDecisionMakerTypes` and `CDecisionMakerTypesFileLoader` are
  declared in `PedIntelligence.cpp`, not the header: `Events.cpp`, `Init_overlay.cpp`, `script4.cpp` and `Game.cpp` each
  declare their own `CDecisionMakerTypes` and include `PedIntelligence.h`, so a class there is a redefinition.
- Placeholders were named from Android's file order and their bodies: `nullsub_403` is `~CAttractorScanner` (between
  `GetClosestObjectInRange` and `Clear`), `nullsub_404` `ScanForBuildingPotentialCollisionEvents` (Android's only empty
  one-argument function before `SetTimer`), `nullsub_405` `CVehicleThreatScanner::ScanForVehicleThreatEvents` (`ret 14h`,
  five arguments, empty, between `IsScanPermitted` and `CDecision::SetDefault`) and `nullsub_406` `~CEventScanner`
  (empty, just before `CEventScanner::Clear` as in Android).
- PC's `CDecision::Set` takes no running sum: it converts each probability straight to a byte. `CAttractorScanner::Clear`
  stores the search distance and then overwrites it with 25, where Android has a `?:`.
- `_pedDecisionFileNames` became `_ZN29CDecisionMakerTypesFileLoader15ms_ped_DM_NamesE` in `asm/data/008cc160_unk_8cc160.asm`
  for the name check.
- Headers were copied from open PRs where they declare the same things: `TaskSecondary.h` whole and `ClearAnim` from
  `chunk-266-tasksecondary`, `TaskPlayer.h` and the `GetTaskFighting`/`GetTaskUseGun`/`GetTaskHold`/`SetTaskDuckSecondary`
  lines from `chunk-264-taskplayer-zsrv`, `ClearTasks` from `chunk-50-player-zsrv`, and their `TaskTypes.h` lines.

Next: the scanners' big functions (`ScanForEntitiesInRange`, the attractor scans `5fffd0`-`6002f0`), `sub_6008a0` (it
builds `CEventEditableResponse` events, among them `CEventHealthLow`; not placed yet) and the rest of the chunk from `601bb0`.
