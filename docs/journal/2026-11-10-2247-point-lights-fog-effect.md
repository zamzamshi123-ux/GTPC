# The point lights' fog effect

## Done

- `CPointLights::RenderFogEffect` (7002d0, #297) is a draft in `PointLights.cpp`. It's Android's source changed to the
  PC's older shape:
  - the coordinates are cut to 16 bits (`(Int16)MinX`) and rounded down with `X - X % 4`;
  - the sprite's index is `((X >> 2) ^ (Y >> 2)) & 15` (`X / 2` for point lights), tested on its low bit and then
    shifted;
  - the light type is tested with ifs: directional first, then point, fog-only and fog-only-always;
  - the intensity is written in the original's operand order.
- Its instructions and frame size are the original's. Only the locals' stack slots differ (76 bytes).
- `FogSizes` is in `.data` between other files' data, so it's `extern`, with an alias row to `unk_8d5068`.

## Learned

- Two things set the frame's size here:
  - Separate variables for the second set of differences (`DiffX2`, `DiffY2`). In the original they're in the same
    slots as the first ones, but with one shared pair of variables the frame is 4 bytes smaller.
  - `ScaleX` and `ScaleY` declared in each branch.
- Without float copies of X and Y, the first dot product keeps `DiffY` on the FPU stack and adds the terms the other
  way round. The original stores it and starts from `DiffX`.
- Which register each of the four inlined `TheCamera.GetPosition()` copies gets moved with unrelated changes nearby. A
  named `FogPos` in the point light branch put them in the original's order.
- The order of the function's declarations changed nothing: I tried 16 shuffles.

## Left

- The slots: the original keeps the float Y in the slot of the integer Y it's loaded from. Size, MinX, MaxX and the
  inner loop's start are one slot higher. These didn't move it:
  - `fX` and `fY` declared together, separately, at function scope or in the other order;
  - a `RecipZ` local in either branch;
  - `GroundZ` declared in its branch.
