# 2026-12-04: a fire near a BMX no longer sets CJ alight across the map (#4949, fire1)

The user saw CJ go up in flames when a bike caught fire, even off the bike and far away, in the original game too.

**Cause.** `CFire::ProcessFire` looks, 1 frame in 32, for vehicles within 2 m of the fire that aren't burning. A
motorbike or car takes a fire of its own (`StartFire(pVehicle, ...)`). A BMX doesn't: PC sets `FindPlayerPed()` on fire
(`DoStuffToGoOnFire` + `StartFire`) and bursts the BMX's nearest tyre. Nothing tests that the player rides that BMX,
or where he is, and as the BMX never gets an `m_pFire`, it happens again whenever CJ's own fire has gone out. A
parked or NPC's BMX beside a burning car or bike, a molotov's fire or any other fire keeps setting CJ alight until he
dies. Android's Fire.cpp is the same. Nothing else links a vehicle's fire to the player at a distance: the bike's own
engine fire (health under 250) is only the `fire_bike` effect, with no `CFire`, and the explosion after 5 s sets
on fire only peds within its radius (`SetPedsOnFire`, 6 m, not in a vehicle) and starts ground fires 1-2 m from the
wreck.

**Fix** (`GTA_FIXES`): the BMX branch sets the player on fire only when he is the BMX's driver. A player riding a BMX
through a fire still catches fire, as PC meant; one standing by the fire catches it from the fire itself (PC's own
1.1 m test, which skips a player in a vehicle). The tyre bursts as before. An NPC's BMX: its tyre bursts, nobody
burns (as PC, minus CJ). The matching builds don't define `GTA_FIXES`: the bytes are the same.

**Checked** with the scene hook (Grove Street, CJ 32 m from the vehicle; a local test block in the hook, not
committed, logging CJ's `m_pFire` and health every 10 frames and every `StartFire` on CJ with its caller):

| Build | BMX, fire 1.5 m from it, CJ 32 m away | BMX ridden by CJ, fire 1.5 m away |
| --- | --- | --- |
| port, before | CJ on fire at frame 132 after the scene; caller `CFire::ProcessFire`, the call before `FindTyreNearestPoint` | on fire |
| port, `GTA_FIXES` | never on fire in 540 frames | on fire |
| PC hook exe (`build.py --nonmatching --link7`), wine | on fire at frame 119, again at 469 and 632; dead and at County General by frame 1200 | not run |
| PC hook exe `--fixes`, wine | never on fire in 1220 frames | on fire (and again each time it went out) |

Port, before, motorbike (NRG-500) with CJ 32 m away: health 240 (it was asleep, so no burn), a fire 1.5 m from it (the
bike burns, CJ doesn't), `BlowUpCar` (the wreck burns, CJ doesn't). CJ riding an NRG-500 that blows up is killed
outright by the explosion (health 0, not set on fire), with or without the fix.
