# 2026-12-04: timecyc.dat's directional light multiplier and its broken rainy countryside line (GTA_FIXES, from SilentPatch, sp4, #5007)

**Done.** SilentPatch's three timecycle fixes (SilentPatch for GTA SA, MIT, by Silent, used with his permission): the
illumination value defaults to 1.0 when the file has none, it takes any value from 0 to 2 rather than only 0, 1 and 2,
and the red-tinted rainy countryside evening is read right. Rewritten as plain source under `GTA_FIXES` in
`CTimeCycle::Initialise` (Init_overlay.cpp).

**Cause, in our source.**
- `sscanf` reads 52 values a line, the last the directional light multiplier (`fDirLightMult`), but none of PC's
  timecyc.dat's 184 lines has it (51 values each), so it kept whatever its stack slot held: 0 in our cl 13 build, so
  `CTimeCycle::m_fDirectionalLightMultiplier` was 0 at every hour and weather.
- `m_nDirectionalMult` is a byte percentage, and PC stored the float in it before multiplying by 100 (the original's
  ftol at 5bbfc9, then the fild/fmul), so a value's fraction was dropped.
- RAINY_COUNTRYSIDE's 8PM line starts `255` where the ambient colour's three values belong (49 values), so each value
  after it went two slots early: ambient 255 167 198, the objects' ambient 223 255 255, and so on.

**The change.** Under `#if defined(GTA_FIXES)`: the multiplier starts at 1.0 before each line; a line with three or
more values missing is read again skipping its first value, with the ambient colour of the last good line, as
SilentPatch does; the multiplier is stored as `fDirLightMult * 100.0f`.

**Checked** with the scene hook under wine, a probe logging the table after loading: the PC build's multipliers were
all 0 and the 8PM line shifted as above; the `--fixes` build's were all 100 and the line read amb 21 21 21, objects
167 198 223, sky 40 40 40 / 70 70 70. In grove-hud's frame, the car and CJ take the sun's directional light with
`--fixes` (the white car is white, not cream). The values between 0 and 2 weren't seen (PC's file has none).

**Next.** #5007's visual items.
