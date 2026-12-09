# 2026-11-30: (mfx) magic numbers: Fx_c's effects (#4514, part of #4452)

## Done

- `Effects/fx.h`: Fx_c's camera distances `FX_CULL_DIST` (25, 18 functions), `FX_FAR_CULL_DIST` (150, sparks and bullet
  impacts), `FX_SPARKS_HALF_RATE_DIST` (15), and the wheels' `FX_WHEEL_FAR_DIST` (20) and `FX_WHEEL_NEAR_DIST` (8). Also
  AddBlood's pool times (2000, 8000).
- fx.cpp's AddParticle calls use fxSystem.h's `FX_NO_ZROT`, `FX_LIGHT_MULT_FULL` and `FX_LIGHT_MULT_LIMIT` (#4527,
  which this branch is on).

About 105 literals, all names invented and marked `// real name unknown`: Android has the literals.

## Left

- Each effect's particle tuning (FxPrtMult_c's multipliers, speeds, spreads and sizes), the shadows' arguments, the
  frame masks and the wheel sand's `0.7f` light limit: one-off values, read in place.
