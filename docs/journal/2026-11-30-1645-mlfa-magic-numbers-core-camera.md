# 2026-11-30: (mlfa) magic numbers, Core: Camera's default field of view, hit spheres and cutscene splines (#4543, part of #4452)

## Done

A careful pass over Camera.cpp's literals (Camera.cpp/.h are free: #3751 and #4456 are closed, #4475's Camera.h
claim released), naming only values that are clearly one quantity, plus cutscenecamera.cpp:

- Draw.h's `DEFAULT_FOV` (70.0f) for the 45 `70.0f`s that are the default field of view: the cameras' `FOV = 70.0f`
  and `newFOV`/`fDesiredFOV`/`curFOV` starts, the `FOV > 70.0f` / `< 70.0f` clamps, the car cameras' fade back to it,
  the aim camera's `(70.0f - FOV)` zoom fractions, the cinematic cameras' `newFOV / 70.0f` near-clip scale and
  CCamera::Process's `LODDistMultiplier = 70.0f / CDraw::GetFOV()` (the scale Draw.h's comment describes).
- PedModelInfo.h's `NUM_PED_COL_SPHERES` for the two loops over the ped's hit col model's spheres, and its
  `PED_SPHERE_HEAD` for `m_nPieceType == 9` (the afro scaler's test).
- Camera.h: `NUM_CAM_PATH_SPLINES` (4, invented, `// real name unknown`) for `m_arrPathArray[4]` and
  DeleteCutSceneCamDataMemory's loop; Process_FlyBy's starting markers 11 and 5 are written as
  `NO_OF_ELEMENTS_IN_VECTOR_PATH + 1` and `NO_OF_ELEMENTS_IN_FLOAT_PATH + 1` (the second point's time, as its comment
  says), with the DWARF's own constants.

About 52 literal sites, 1 new `#define`. No new `#include`: Camera.h reads Draw.h, Camera.cpp reads PedModelInfo.h.
A define that expands to the very token it replaces can't change the bytes.

## Decided

- Not the default FOV, so left: `DEGTORAD(70.0f)` angles, AIMWEAPON_EXTRA_MELEE_FIGHTING_BETA, the MaxHorizontalAngle
  `70.0f * PI / 180.0f`s, the `Speed` clamps, and the stick sensitivity's `5.0f / 70.0f * (FOV / 80.0f)` (its 70 may
  be a FOV, but the 80 beside it isn't, so the pair stays). The idle camera's `zoomFarthest`, the heli settings'
  `zoomFOVStart` and the cinematic cameras' `nearFOV`/`startFOV`/`nearFOVPlane` statics are tuning that happens to be
  70 and keep their literals.
- The tuning statics (HELI_CAM_*, gTimeOutDefault...) already have names; colours, blur types, unit conversions,
  sentinels and the path layout's element offsets (`- 9`, `+ 2`) stay literals.
- Replay's `REPLAY_FOV` (70.0f, replay.h) is the same quantity as `DEFAULT_FOV`: a follow-up for the one-name pass.

## Gates

build.py `matches` (23343eaae1b8ec10; normal as config), try-func --all 0 failed, `--nonmatching` built (0 C4005),
check-relocation: 0 bytes unexplained, 0 alignment lost.
