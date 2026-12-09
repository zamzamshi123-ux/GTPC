# 2026-12-04: a New Game resets what the last game left behind (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's New Game resets (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten
as plain source under `GTA_FIXES` at the start of `CGame::ReInitGameObjectVariables` (Game.cpp).

**Cause, in our source.** A New Game or a load started from a game in progress goes through
`ReInitGameObjectVariables`, and nothing it calls sets these again: they're set only by their static initialisers,
`CCarCtrl::Init` and `CGarages::Init` (both run once, at the first start) and the scripts. So they carried over:

| variable | set by | what carried over |
| --- | --- | --- |
| `CGameLogic::bPenaltyForDeathApplies`, `bPenaltyForArrestApplies` | script12.cpp (the girlfriends) | keep weapons after wasted/busted |
| `CGarages::RespraysAreFree`, `BombsAreFree` | script4.cpp; `CGarages::Init` (bombs only) | free resprays and bombs |
| `CCarCtrl::LastTimeAmbulanceCreated`, `LastTimeFireTruckCreated` | carctrl.cpp | the old game's clock time: the new clock starts at 0, so no ambulance or fire truck came for as long as the old game had run |
| `CCarCtrl::TimeNextMadDriverChaseCreated` | `CCarCtrl::Init` | the old game's countdown |
| `CPlayerPed::bHasDisplayedPlayerQuitEnterCarHelpText` | TaskCar.cpp | the "To stop Carl..." help, never shown again |
| `CStats::m_CycleSkillCounter`, `m_SwimUnderWaterCounter`, `m_WeaponCounter`, `m_LastWeaponTypeFired`, `m_DeathCounter`, `m_MaxHealthCounter`, `m_AddToHealthCounter` | Stats.cpp | the progress to the next stat rise (`CStats::Init` clears the other counters, not these) |

**The change.** Under `#if defined(GTA_FIXES)`, `ReInitGameObjectVariables` first sets them to their starting values,
as SilentPatch does (the mad driver timer to a new random 600-1200 s, as `CCarCtrl::Init`). A load reads the saved
ones (the penalties, the free resprays and bombs, the help text flag) back after this, so a load keeps them.

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list: the text IPL's pickups, car generators and stunt jumps on a New Game.
