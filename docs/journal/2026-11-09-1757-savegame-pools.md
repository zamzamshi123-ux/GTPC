# The vehicle and ped pools' Save and Load (#219)

a1_1 note: four functions in `savegame_overlay.cpp`, from Android's source.

## Done

- `CPools::SaveVehiclePool` (5d4800), `LoadVehiclePool` (5d2a20), `SavePedPool` (5d4b40) and `LoadPedPool` (5d2d70)
  match.
- PC saves less than Android: only empty mission vehicles (no driver, no passengers) and only the player on foot.
  Nothing follows a vehicle's own data (no train flags, driver or passengers), and loading makes only the player again,
  with no model streaming or special characters. LoadVehiclePool doesn't keep the player's in-vehicle flag and adds
  nothing to the mission cleanup.

## Learned

- `NumOfVehiclesLoaded`'s zero store came before the first read call only with the initialiser on the declaration;
  Android sets it just before the loop.

## Next

- #219's other functions (`CPlayerPed::Save`/`Load` and the rest of the chunk's list) aren't mine.
