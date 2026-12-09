# 2026-12-04: a stored train comes back as a train, and a stored car's or bike's bomb still works (GTA_FIXES, from SilentPatch, spB, #5007)

**Done.** Two SilentPatch fixes (SilentPatch for GTA SA, MIT, by Silent, used with his permission) in one function,
`CStoredCar::RestoreCar` (garages.cpp), rewritten as plain source under `GTA_FIXES`: "trains can now be saved in
garages, and the game no longer crashes when spawning stored trains" (SilentPatch hooks the `CAutomobile` constructor
call at 4480d0, `RestoreCar`'s `default:`) and "bombs in cars stored in garages now save properly" (SilentPatch wraps
`RestoreCar`'s two callers, 448550 and 4485c0).

**Cause, in our source.**

- *Trains.* `CGarage::StoreAndRemoveCarsForThisHideOut` stores every vehicle inside the garage that isn't a mission
  vehicle, a derailed train included, and `CStoredCar::StoreCar` keeps its model. `RestoreCar` picks the class to build
  from the model's `GetVehicleClass()`, with cases for the monster truck, quad, heli, plane, bike, BMX, trailer and boat,
  and `default:` `new CAutomobile(...)`. `VEHICLE_TYPE_TRAIN` falls to the default, so a train's model is built as a
  car, and the game crashed when the garage gave it back.
- *Bombs.* `StoreCar` keeps `BombOnBoard` for a car or a bike (`GetBaseVehicleType()` `VEHICLE_TYPE_CAR` or
  `VEHICLE_TYPE_BIKE`, the bomb shop's own test), but `RestoreCar` gives it back only when the new vehicle's base type
  is `VEHICLE_TYPE_CAR`, so a bike's bomb is lost. And it never sets `pBombOwner`: the bomb shop makes the player the
  owner (`CGarage::Update`), and `CWorld::UseDetonator` sets off only the remote bombs whose owner is the detonator's
  user, so a remote bomb in a stored car never went off; an ignition bomb's explosion had no inflictor.

**The change.** Under `#if defined(GTA_FIXES)`:

- a `case VEHICLE_TYPE_TRAIN:` makes a `CTrain`, then derails it as `CTrain::ProcessControl` does when a train comes off
  the tracks on a bend (`bDerailed`, no infinite mass, collisions processed), as SilentPatch has it. `train.h` is
  included under `GTA_FIXES` only;
- cars and bikes get `BombOnBoard` back, and a vehicle with a bomb gets `FindPlayerPed()` as its `pBombOwner`, as
  SilentPatch has it and as the bomb shop sets it.

The original's test stays in the `#else`. The matching builds don't define `GTA_FIXES`: same bytes.

**Next.** #5007's list.
