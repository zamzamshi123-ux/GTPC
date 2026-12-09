# The weather audio's UpdateParameters

## Done

- `CAEWeatherAudioEntity::UpdateParameters` (505a00, #141) is a draft in `AEWeatherAudioEntity.cpp`, from Android's
  source and the asm. It's the original's size (0xe00), and 33 bytes differ, all in one schedule in the thunder.
- The file's statics are Android's, at 8cc2a4 on in `.data` and at b6baf8 and b6bafc in `.bss`. The function's four
  statics are at b6bc68 to b6bc74. All of them have alias rows, as the nonmatching build doesn't find them otherwise.
- Where the PC differs from Android:
  - The events are an `if` chain, and each case returns. Wind and city noise outside the main map fall through to a
    shared tail. That tail steps the volume down by `AE_WIND_VOLUME_STEP_DOWN_SIZE` to -50, then stops the sound.
  - The city noise's boost (0) and frequency scaling (1) are set at the top of the function.
  - The right side's distance is from `vLeftStartOffset`, as it is in Android.

## Learned

- The height ratio and the wind clamps want the constant first: `0.0f > (x > 1.0f ? 1.0f : x) ? 0.0f : (...)` gives
  the original's `fld 0; fcomp st(1)`. For the wind, the inner test is `1.0f < WindClipped`.
- `fOldEmittedVolume - 0.3f - MIN(1.3f, residue)` inside the `MAX` makes cl store `fOld - 0.3` to a stack slot, as the
  original does. Subtracting 0.3 first, as a statement, keeps it in a register.
- The wind's volume steps and the shared tail read `GetEmittedVolume()` once into a local, then use `MIN` and `MAX`.
- Written as `fVelocityScalingFactor * 1.75f + 1.75f`, cl folds the frequency scaling into `(x + 1) * 1.75`.
  `(fVelocityScalingFactor * 1.75f) + 1.75f` keeps the original's `fmul`, then `fadd`.
- Android's `vRightStartOffset` and `vRightEndOffset` as `vLeftStartOffset * -1.0f` and `vLeftEndOffset * -1.0f` give
  the original's 0x94 frame. Negating the offsets in place, or inside the call, does too, but it moves the multiplies.

## Left

- The thunder computes `FadeInMs`'s `shr` and `imul` after the `Log10`'s `fyl2x`, where the original computes them
  before it. Writing `FadeInMs` first, as `600 - x * 500`, in its own scope, or with the volume added last didn't
  change that.
