# 2026-12-04: a deleted vehicle leaves the vehicles of interest, so no random car is impounded (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** SilentPatch's "fixed a glitch where random cars would end up being impounded to the garage, replacing
player's vehicles" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under
`GTA_FIXES` in `CVehicle::~CVehicle` (Vehicle.cpp).

**Cause, in our source.** `CPlayerPed` registers the vehicle the player leaves with
`CCarCtrl::RegisterVehicleOfInterest` (`apCarsToKeep`, a few slots kept for `CARS_TO_KEEP_TIME`). The streamer doesn't
remove those, and `CWorld::ClearExcitingStuffFromArea`, which missions call when they start, stores every vehicle
`IsThisVehicleInteresting` says yes to in the nearest impound garage (`CGarages::StoreCarInNearestImpoundingGarage`) and
takes it off the list before deleting it; so do two script commands. Any other deletion (the streamer's, a wreck's,
`CCarCtrl`'s clean-ups) leaves the pointer in the list. The vehicle pool reuses the slot, so the next vehicle made
there, a random car, is "interesting": it isn't streamed out, and the next mission start impounds it, where it can
take the player's car's place in the impound garage.

**The change.** Under `#if defined(GTA_FIXES)`: `~CVehicle` calls `CCarCtrl::RemoveFromInterestingVehicleList(this)`
right after `CReplay::RecordVehicleDeleted`, where SilentPatch hooks it.

**Checked** headless (Linux port, i386, scratch probe on `scene-hook.patch`, not committed): the frame after the
scene's ready point the probe makes an Infernus (`CCheat::VehicleCheat`), registers it, deletes it, then makes and
deletes Infernuses until one lands in the same pool slot (the 110th). PC: the deleted vehicle's pointer is still
interesting, and so is the new car in its slot. Fixed: neither is. The impound garage itself wasn't driven to.

**Next.** #5007's list.
