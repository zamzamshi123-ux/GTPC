# 2026-12-04: an exploded car loses the wheel its suspension lost (GTA_FIXES, from SilentPatch, spE, #5007)

**Done.** SilentPatch's "improved the behavior of exploded cars losing their wheels" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CDamageManager::FuckCarCompletely`
and the four `BlowUpCar`s SilentPatch hooks.

**Cause, in our source.** `CDamageManager::FuckCarCompletely(false)` marks one wheel `DT_WHEEL_MISSING` with
`m_Wheel[CGeneral::GetRandomNumberInRange(0, 3)]`. The int `GetRandomNumberInRange` is `(int32)(num * (max - min)) +
min` with `num` under 1, so it gives 0 to 2: `REAR_RIGHT_WHEEL` (3) never comes off. `DoBurstAndSoftGroundRatios`
drops the missing wheel's suspension, so the car sinks on that side. But `CAutomobile::BlowUpCar`,
`BlowUpCarCutSceneNoExtras`, `CHeli::BlowUpCar` and `CPlane::BlowUpCar` all call
`SpawnFlyingComponent(CAR_WHEEL_LF, CG_WHEEL)` and hide `CAR_WHEEL_LF`'s atomic, whichever wheel was dropped: the
front left wheel always flies off, and two times in three the car sinks on a side that still shows its wheel.

**The change.** Under `#if defined(GTA_FIXES)`: `FuckCarCompletely` picks from `0` to `MAX_WHEELS`, and the four
`BlowUpCar`s call a new `CAutomobile::HideDestroyedWheels`, which spawns and hides every wheel the damage manager has
as missing, as SilentPatch does: front left `CAR_WHEEL_LF`, front right `CAR_WHEEL_RF`, a rear one with its middle
wheel (`CAR_WHEEL_LM`/`LR`, `CAR_WHEEL_RM`/`RR`). A node that's missing or already hidden is left alone.
`BlowUpCarCutSceneNoExtras` hides without spawning when `bDontSpawnStuff` is set (PC hid the front left wheel then
too), and does nothing with `bNoExplosion`, where `FuckCarCompletely(true)` keeps the wheels (PC still spawned a front
left wheel there, leaving the car's own in place). Like SilentPatch's, a plane blown up with its gear up, which has
all four wheels marked missing, now loses all of them.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
