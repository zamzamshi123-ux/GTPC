# CWaterLevel::RenderBoatWakes

## Done

- `CWaterLevel::RenderBoatWakes` (6ed9a0, #287) is a draft from Android's source, in `WaterLevel.cpp`. It was still in
  asm. It's 10 bytes short of the original's 0x400, and its comment says what's left. (`config/functions.csv` calls
  6ed9a0 `RenderAndEmptyRenderBuffer`; its asm's label is `RenderBoatWakes`, which is what it is.)
- Where the PC differs from Android:
  - it sets the raster `texWaterwakeRaster` straight;
  - the speed byte is converted to a float once and used twice;
  - the wake widens by `speed * 0.04f + 0.5f`, divided by the lifetime before it multiplies the time left;
  - the first point's alpha is `speed * 0.01f` times 0.0f, with no 0.15f added;
  - it passes `fWaveZ` to `RenderWakeSegment` for the first width, which `RenderWakeSegment` doesn't read.

## Learned

- cl factors `a + a * x` into `a * (x + 1.0f)` (`fadd 1.0`, then `fmul`). The original's `fmul a` then `fadd a` came
  from the product in one statement and `+= a` in the next.
- `speed * 0.01f * 0.0f` folds into one multiply. The original multiplies twice, which `x = speed * 0.01f; x *= 0.0f;`
  gives.
- With a `(1.0f / 30.0f)` written out, cl multiplies in another order. Android's `/ 30.0f` and `/ 3.0f` give the
  original's reciprocal multiplies.
- `CVector2D`'s `operator*` and `operator/` in `Vector2D.h`, as Android has them, changed the matching build's code in
  `EventHandler.cpp` and `Stats.cpp` (7 bytes). They stay in each file that needs them, as `TaskJumpFall.cpp` does.

## Left

- cl keeps `vec2dDirA` on the x87 stack through the wake loop. The original keeps only `fWakeWidthA` there and copies
  the vector through `ecx` and `edx`.
