# 2026-11-14: solo84, line-diff over eighteen more game files

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in Population, streaming, Renderer,
  Shadows, Coronas, clouds, font, text, messages, Frontend, weather, WaterLevel, zones, darkel, Explosion, Fire, Wanted,
  gamelogic and the thirteen script files: 630 results, 85 that didn't compile (most of font and messages), 50 mobile
  rewrites (similarity under 0.85), 89 with hunks of ours alone once spacing, folded lines and tagged sites are dropped.
  Read all 89 but the script command handlers (zyqvolt's) and the two files whose chunks are held (WaterLevel #287,
  gamelogic #41: their candidates are left for the holders, below).
- Switched to the original's form (each matches alone, and the full build does):
  - `CStreaming::GetDefaultCopCarModel` (407c50): `desiredCop` before `desiredCopCar`, Android's order.
  - `CClouds::Update` (712ff0): `float AngleDiff = TheCamera.Orientation - 0.85f;`, then `CloudRotation +=
    CMaths::Sin(AngleDiff) * 0.001f * CWeather::Wind;` and `IndividualRotation += 60.0f * (CTimer::GetTimeStep() *
    CWeather::Wind * 0.5f + 0.3f);`, read off the rows: 295's `-` at 42; 297's `*` at 42 and 51 and Wind at 53, with
    the inlined Sin on that line; 300's `*` at 30, 55 and 72 and `+` at 79. Ours had the Sin in AngleDiff's line and the
    products in another order, and Android has a third order.
  - `CDarkel::Update`, `DrawMessages`, `ResetOnPlayerDeath`, `FailKillFrenzy` and `StartFrenzy`: the inlined
    `CTimer::GetTimeInMilliseconds()` the DWARF lists at each site, for `CTimer::m_snTimeInMilliseconds`; StartFrenzy's
    `TimeLimit` before `TimeOfFrenzyStart` (758, 759) and its inlined `GetWeaponType()` (765).
  - `CWanted::ReportCrimeNow` (562120): Android's if/else with a `Max` in each arm (its note reads 804's column), for
    one `Max` round a ternary.

**Learned**
- A line whose operators all sit at one column is a macro even when its operations are several: gamelogic's
  `NewHeading = RADTODEG(f2PlayerStartHeading)` multiplies and divides at column 20 (381), where ours multiplies once by
  the folded constant. UpdateSkip's `SetHeading(...)` (1803) multiplies once by a constant, so its `* (PI / 180.0f)` is
  the original's and Android's `* PI / 180.0f` isn't.

**Left**
- `CGameLogic::Update` (442ad0): its three `NewHeading = f2PlayerStartHeading * RADTODEG;` would be
  `* 180.0f / PI` (both operations, at one column), which matches; #41 is zsrv's, so untouched.
- `CWaterLevel::TestTriangleToGetWaterLevel` (6e5e90): `OneMinusAlongX` isn't in the DWARF (only AlongX and AlongY in
  that block) and Android's in-place `(1.0f - AlongX)` is 76 bytes off: a #2503 site for #287's holder.
- `CTheScripts::ProcessAllSearchLights` reads `m_pMat` where Android has `GetMatrix()`; PC's binary doesn't allocate, and
  Placeable.h is off limits here.
- `CText::CText`'s store order (Android's is 2 bytes off, the rows don't place every store), `CWeather::RenderRainStreaks`'
  products (most rows hoisted), the rest mobile changes, PC-only code or mispairs.

**For Android issues** (the maintainer's)
- `CClouds::Update`: the three lines as above (295, 297, 300).
- `CGameLogic::UpdateSkip`: `SetHeading(SkipDestinationOrientation * (PI / 180.0f))`, one multiply (1803:38).
