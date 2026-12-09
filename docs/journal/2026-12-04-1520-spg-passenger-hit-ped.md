# 2026-12-04: passengers comment on running peds over, not on pushing them (GTA_FIXES, from SilentPatch, spG, #5007)

**Done.** SilentPatch's "Pushing pedestrians against the wall with a vehicle will not trigger passenger's voice lines
anymore - instead, now they are triggered when the player runs over pedestrians" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CPed::KillPedWithCar` (PedFight.cpp)
and `CAutomobile::VehicleDamage` (Automobile.cpp).

**Cause, in our source.** The only place a passenger of the player's car comments on hitting a ped
(`CONTEXT_GLOBAL_CAR_HIT_PED`) is `CAutomobile::VehicleDamage`, in the block run when a collision damages the car:
so a ped gently pushed against a wall, which damages the car, made the passengers comment, and knocking a ped down,
which `CPed::KillPedWithCar` handles, didn't. And `CAR_HIT_PED` has lines only for the gang and girlfriend voices
(row 36: -1, -1, -1, 58, 5), while the pedestrians' voices have `TAXI_HIT_PED` (row 223: 54, ...). SilentPatch wraps
a `GetColModel` call in `KillPedWithCar`'s knock-down branch (`5F05CA`, 1.0 US) to have a random passenger say
`CAR_HIT_PED`, or `TAXI_HIT_PED` when that has no line, and makes the `Say` at `6A8298` (`VehicleDamage`) skip
`CAR_HIT_PED`.

**The change.** Under `#if defined(GTA_FIXES)`:
- `CPed::KillPedWithCar`: when the player's vehicle knocks a ped down (the branch for an impulse over 12 that also
  shakes the pad), a random passenger says `CAR_HIT_PED`, or `TAXI_HIT_PED` if that plays nothing.
- `CAutomobile::VehicleDamage`: a passenger says nothing for a collision with a ped; `CAR_CRASH` for anything else as
  before.
The originals are in the `#else` branches.

**Next.** spG's speech items on #5007 are done.
