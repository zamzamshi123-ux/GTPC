# 2026-12-04: the frame-rate fixes multiply per-time-step values directly (GTA_FIXES, fpsc, #4956)

The user's decision: the GTA_FIXES frame-rate fixes stop using #5022's reference-rate macros
(`SIMULATION_PER_FRAME` and the rest, in `Timer.h`) and multiply a value already per time step by
`CTimer::GetTimeStep()`, as SilentPatch writes its time-step code. The reference stays PC's 25 fps, a frame of 2.0 of
time step, so at 25 fps every site gives what PC gives, and at every other rate what it gave with the macros.

**The rules** (now in docs/decompiling.md's Fixes section and a comment in `Timer.h`): an amount `x` a frame is
`x / 2` a time step; a factor `f` a frame (a damping) is `Pow(sqrt(f), time step)`, the root precomputed; a floor or
threshold worth a frame is its per-step value times 2.0; something done once a frame is done once every 40 ms of the
game clock. Each constant is named at its site with PC's value a frame in its comment.

**The sites.**

| site | macro form | now |
| --- | --- | --- |
| AESoundManager.cpp, Doppler interval | `(UInt32)SIMULATION_REFERENCE_FRAME_MS` | `40` |
| Physical.cpp, ApplyAirResistance | `SIMULATION_FACTOR_PER_FRAME(0.99f)` | `Pow(TURN_SPEED_DAMP_PER_TIME_STEP 0.9949874f, ts)` |
| Physical.cpp, PedPushSpeed | `ts >= SIMULATION_REFERENCE_TIME_STEP` | `ts >= PED_PUSH_REFERENCE_TIME_STEP` (2.0f) |
| PlayerPed.cpp, sprint tap | `fHoldSub * (SIMULATION_REFERENCE_TIME_STEP - ts)` | `fHoldSub * (SPRINT_TAP_TIME_STEP - ts)` (2.0f) |
| weather.cpp, AddRain | `SIMULATION_PER_FRAME(1.0f)` | `RAIN_FRAMES_PER_TIME_STEP * ts` (0.5f) |
| TaskAttack.cpp, ControlGunMove | `SIMULATION_PER_FRAME_AT_REFERENCE(USE_GUN_MOVE_MAX_ACCEL)` | `USE_GUN_MOVE_MIN_RAMP` (0.14f) |
| TaskPlayer.cpp, swimming | `SIMULATION_REFERENCE_TIME_STEP / max(0.01, ts)` | `SWIM_STROKE_TIME_STEP / max(0.01, ts)` (2.0f) |
| Automobile.cpp, ProcessBuoyancy | `SIMULATION_PER_FRAME(m_fMass * 0.001f * PHYSICAL_GRAVITY)` | `m_fMass * 0.0005f * PHYSICAL_GRAVITY * ts` |
| Automobile.cpp, bonnet drag | `SIMULATION_PER_FRAME(fDrag)` | `fDrag * BONNET_DRAG_PER_TIME_STEP * ts` (0.5f) |
| Floater.cpp, CalcBuoyancyForce | `SIMULATION_PER_FRAME_AT_REFERENCE(V * B) * 4` | `V * B * BUOYANCY_SURFACING_TIME_STEP * 4` (2.0f) |
| Vehicle.cpp, ProcessWheel/ProcessBikeWheel | `SIMULATION_PER_FRAME(fDriveDeceleration)` | `fDriveDeceleration *= ts * ROLLING_FRICTION_PER_TIME_STEP` (0.5f) |
| door.cpp, push minimum | `SIMULATION_PER_FRAME(DOOR_SPEED_MIN_LIMIT)` | `DOOR_SPEED_MIN_LIMIT_PER_TIME_STEP * ts` (0.0005f) |
| door.cpp, four dampings | `SIMULATION_FACTOR_PER_FRAME(DOOR_DAMP_RATE_*)` | `Pow(DOOR_DAMP_RATE_*_PER_TIME_STEP, ts)` (0.9848858f, 0.9899495f, 0.9591663f) |
| door.cpp, angle | `SIMULATION_PER_FRAME(m_fAngVel)` | `m_fAngVel * DOOR_ANG_VEL_PER_TIME_STEP * ts` (0.5f) |
| Weapon.cpp, Fire and FireAreaEffect | `SIMULATION_NEW_REFERENCE_FRAME()` | `time / AREA_WEAPON_SHOT_INTERVAL_MS != previous / AREA_WEAPON_SHOT_INTERVAL_MS` (40) |

**door.cpp's m_fAngVel keeps its units** (radians per 25 fps frame, since #4850). Making it per time step would mean
halving, under GTA_FIXES, its caps (`DOOR_SPEED_MAX_CAPPED*`), the slam speed, the chassis spring's apply rate and the
two pops `CAutomobile` writes into it (0.2 and -2.0), for no change in behaviour; so it stays, and its use sites convert.

**Checked.** A standalone C check (not committed) compared every new form with the old macro's arithmetic at time steps
0.1, 0.5, 1, 2 and 3: all within 4e-7 relative, and the 40 ms clock test is identical. The matching build is
unchanged (all gates), `build.py --nonmatching --fixes` builds, and the Linux port builds with GTASA_FIXES.

**Measured.** fps2's scratch scene hook (not committed) on two headless i386 port builds with GTASA_FIXES, one from
main with the macros and one with this change, the same scenes and pads at 25 and 140 fps. The runs aren't
bit-for-bit repeatable (the port's clock), but every figure agrees between the two builds and with fps2's PRs:

| scene | 25 fps, macros | 25 fps, now | 140 fps, macros | 140 fps, now |
| --- | --- | --- | --- | --- |
| Infernus in the sea: 3 m under at | 21.9 s | 21.9 s | 18.6 s | 18.6 s |
| its bob, first 12 s | -1.06 to +0.33 m | -1.06 to +0.32 m | -1.13 to +0.28 m | -1.14 to +0.28 m |
| spray can, rounds a second (3-6 s) | 24.3 | 24.3 | 25.0 | 25.0 |
