# 2026-12-04: the impound garages work: cars and bikes only, the car kept, impounded when busted (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's three impound garage fixes (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES`, in one PR as they're one feature: `CWorld`'s clearing of an
area (World.cpp), `CCarCtrl::PossiblyRemoveVehicle` (carctrl.cpp) and `CGameLogic::Update`'s busted restart
(gamelogic.cpp). spB's `CStoredCar::RestoreCar` fixes (#5061) are left alone.

**Cause, in our source.**

- *Only cars and bikes.* `CWorld::ClearExcitingStuffFromArea` and `ClearCarsFromArea` (the scripts' area clears, a
  cutscene's start, the restarts) store every vehicle of interest they remove (`CCarCtrl::IsThisVehicleInteresting`: one
  the player used) in the nearest impound (`CGarages::StoreCarInNearestImpoundingGarage`), helicopters, planes, trailers
  and boats too. An impound has room for neither and nothing could drive them out; a stored one also takes the place of
  one of the player's 3 cars. Fixed, only vehicles whose base type is a bike (the BMX too) or a car that's not a
  helicopter, plane or trailer (SilentPatch's `CanThisVehicleBeImpounded`) are stored.
- *Recover the last vehicle.* `CGarage::Update` brings an impound's stored cars back
  (`RestoreCarsForThisImpoundingGarage`, which empties their slots) when the player comes within `IMPOUND_OPEN_DISTANCE`
  (60). `PossiblyRemoveVehicle` removes a car off screen past `CAR_REMOVAL_DIST_SMALL` (45), and its three removal tests
  spare only cars in a hideout (`CGarages::IsPointWithinHideOutGarage`), so a car brought back while the player wasn't
  looking at the garage was removed at once and was gone for good. Fixed, the three tests spare a car in any garage
  (`IsPointWithinAnyGarage`), as SilentPatch does.
- *Impound on busted.* `CGameLogic::Update`'s busted restart empties the list of vehicles of interest
  (`CCarCtrl::ClearInterestingVehicleList`) just before `ClearExcitingStuffFromArea`, which impounds only the vehicles
  on that list, so the player's car was removed and nothing impounded. Fixed, the list isn't emptied there;
  `RestorePlayerStuffDuringResurrection` empties it after, as before. The wasted restart is unchanged.

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list.
