# The cinematic cams' IsItTimeForNewcam

## Done

- `CCamera::IsItTimeForNewcam` (51d770, #26) matches. It's Android's, with the PC's right stick in place of
  `CinemaCamera()`, and the cinematic cams' checks pass `true` where Android's pass `false`.
- `Process_DW_HeliChaseCam` and `Process_DW_BirdyCam` are declared in the matching build now, as it calls them. That
  flipped PedGroup.cpp's #1602 pad, which is 11 structs now, not 15.

## Learned

- The PC's stick flag is set while the stick is back near the middle, and cleared once it has switched, the other way
  round from Android's.
- Splitting `if ((Mag > m && Dot > 0) || Mag < n) return true;` into two `if`s lets cl tail-merge the `Mag < n` tests,
  as the original's layout has them. The cases without a dot product are split the same way.
- Case 2's clamp is `if (TempNearClip < 0.05f) TempNearClip = 0.05f;`. `MAX` gives `test ah,0x41; je`, where the
  original has `test ah,5; jp`.
- try-func passed PedGroup.cpp's `AllocateDefaultTasks` with the pad off, where the build didn't. Compiling the file
  with `build.compile_source` and reading the function's bytes from the object was the quick way to sweep the count.
