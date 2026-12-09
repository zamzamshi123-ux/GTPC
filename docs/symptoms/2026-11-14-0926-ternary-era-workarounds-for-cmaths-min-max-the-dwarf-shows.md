# Ternary-era Min/Max workarounds: what the DWARF shows instead

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-15.

Family: order

**Symptom:** after CMaths::Min/Max became the original's if/else, a function that matched with the ternary differs by a
few bytes on x87 or operand order, or a draft that needed a float local for an `x = Max(x, c)` matches without it.
While CMaths::Min/Max were ternaries they compiled like the MIN/MAX macros, so either spelling matched, and statements
had been bent to suit the ternary's temporary numbering.

**Try:** compare the function's CMaths::Min/Max with the DWARF's inlined calls and line table (`locals.py`,
`lines.py --cols`). Each fix below is the DWARF's form, and each matches under the if/else body:
- the macro where the DWARF has no inlined Min/Max: `CAutomobile::ProcessControl`'s wheel counts (6b1880, line 5501
  has only GetTimeStep), `CalculateWavesForCoordinate`'s shading (6e6ef0), `CHeli::ProcessFlyingCarStuff`'s camera
  offset (6c4e60), `CEntity::PreRender` (535fa0) and `UpdateAreaDodgyness` (610560);
- CMaths where ours had the macro: `HandlePlayerBreath` (60a8d0), `DrawTriangleForMouseRecruitPed` (60ba80, Android's
  nested Min(Max())), `CBike::ProcessControl`'s surface shake (6b9250);
- a statement on two lines where the DWARF puts the inlined calls on two: `fSteerLimitNotSkid` (6b1880: Min on 5621,
  ASin and the divide on 5622), the crosshair scale (742cf0: Min 456, Max 457), GenerateHeli's `Coors.z += 200.0f`
  (1567, the add at the `+=`'s column) then the Max (1568), and its last Max inside SetTranslate's arguments (1577);
- a vmul at the column of `*=` on the line after a declaration: FlyAIPlaneInCertainDirection's
  `float Yaw = -OrientationDiff; Yaw *= 10.0f;` (10627-10628), which gives PC's fchs before the fmul;
- MoveVec in FlyAIHeliInCertainDirection is a copy of the move speed (row at `= pHeli->`'s column) with z cleared and
  Magnitude (not Magnitude2D) on the next line but one;
- CTrain::ProcessControl's DerailSpeed and BendyLimit are statics declared in the function (the DWARF lists them at the
  function's scope with no location, as it does carctrl's `static float Tweak`), and the bend test is DotProduct.
Not every form is in the DWARF: `CAERadioTrackManager::UpdateRadioVolumes` has CMaths::Min inlined at both ducking
clamps, but CMaths::Min there is 109-202 bytes off and only MIN matches (FAKEMATCH #2433). Android also has
`Max(GetTimeStep(), 1.0f)` in FlyAIPlaneInCertainDirection, where PC compares 1.0 first (`Max(1.0f, step)`).
