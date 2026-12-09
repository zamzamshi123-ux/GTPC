# getpos2: CTrain::ProcessControl under the if/return GetPosition (not landed)

**Not landed.** This branch is origin/main merged with `game-getposition-switch-wip-zsrv` (CPlaceable::GetPosition as
the original's if/return after the class). `CTrain::ProcessControl` (6f86a0) is still 19 bytes off, and about three hours
of statement-level search found no natural fix, so no code PR was opened.

## What the 19 bytes are

Two sums, not one. The bend test's `DotProduct(Vector1, Vector2)` (the original sums z, x, y; ours y, z, x) and the
end's `(OldPosition - GetPosition()).Magnitude()` (the original z, y, x; ours x, z, y). The `commute` lines give the
split members' numbers: the dot product's x is 1405/1406, y 2046/2047 and z 2144/2145; the magnitude's `$T` x is 2020
and y, z 2287/2289. Under the cl 13 rank (32 times the number, 16 bits, xored with the number >> 11), both sums come out
right exactly when the y members of the dot product and the x member of the difference are numbered 2048 or more, so
their hashes wrap. That needs a shift of +28 to +41 in that range of numbers (or +711 to +724). Under main's ternary
GetPosition they were 2078/2079 and 2052, which is +32.

## Where main's +32 came from

Not every ternary GetPosition. With a ternary copy (`GetPositionT`) at one call site at a time, only the CamShake
call (three `GetPosition()` reads in one statement) and the MapCouldMoveInThisArea call (two) give the +32. One ternary
read alone in that statement gives nothing, and so do the call sites that pass the whole vector (OldPosition, both
CalcDistanceToForbiddenTrainCrossing, SetMoveSpeed, vecFrontPos). So the +32 is a block of numbers C2 takes when an
inline that selects a reference with `?:` is read twice or more in one statement. These things don't take it: the same
`?:` written in the function body, an if/return or if/else inline read twice, a `?:` inline returning a float, ABS or
MAX of an inline getter, an unbracketed float getter (GetMass, GetHeading, GetTimeStep) used as a call argument or in
arithmetic, a `*(m_pMat ? &a : &b)` inline (+29, which fixes the magnitude but not the dot product).

## Tried, none moves both sums (logging compile, the two sites' member numbers)

- Unused `int zzN = 0;` at the top: 1 to 12, 16, 20, 24 and 28 fail; with try-func, 30, 31, 33, 34, 36 and 40 differ
  (4 to 315 masked instructions) and exactly 32 matches the whole function. So it really is one block of 32 numbers.
- #2323's three reference locals (u45's colModel, vecMax, vecMin) in any subset: they count as unused locals do.
- The DWARF's forms: SetTurnSpeed(-1.0f * m_vecTurnSpeed) in the derailed block (both, or one), SetMoveSpeed or
  SetTurnSpeed(0, 0, 0) for the static-frame zeroing. Getters for direct reads: GetMoveSpeed at the crossings,
  averages and front position, GetTurnSpeed, GetModelIndex (570 test, front position), GetMass in the buoyancy.
- Vector assignments member by member (TempFront, TempUp, the zeroing), TempFront declared before TempUp,
  `GetForward()` for `GetMatrix().GetForward()`, `GetMatrix().GetTranslate().x` stores, brackets on the heading
  difference and the lighting blend, WagonLength on one line, a `const CVector &` local for CamShake's position, the
  matrix's tx/ty for MapCouldMoveInThisArea, `for` loops for the derail and station walks, every equivalent spelling of
  the wheel height (`-WheelHeight + limit`, `+=`, negated at the declaration).
- Code changes (so not the original): Android's NumWagons + 3, MIN argument order, brake ternary, wheel height order,
  station limits arms, the x and y turn clamps as MIN/MAX macros, nested Min/Max or Clamp, unbracketed train.h
  getters.

Steam has no pair for 6f86a0. libGTASA's DWARF lists only one inlined GetPosition at the CamShake line (1056) and
none at MapCouldMoveInThisArea's (1434), where clang reuses the pointer from line 859, so it says nothing about the
original's text there.

## What's next

The original takes about 32 numbers that this text doesn't, before the split members get theirs, without changing a
byte. The only construct found that does it is the CSE of a reference `?:` inline in one statement. The next step is
finding what C2 takes a block of 32 numbers for (IDA on C2, as in ida/x87 and ida/reg), then looking in the PC-only
parts of the function (derail speeds, turn clamps, buoyancy) for natural code that does the same. Helpers are in
`.wt/getpos2/build/gp2/`: lvar.py (logging compile of variants, prints both sites' numbers), ev.py (rank verdict),
rank.py (the windows), var.py (try-func variants, masked diff count), lc.sh.
