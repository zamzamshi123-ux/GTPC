# 2026-11-23: fmv (2), Bike.cpp's written-out steering-lock conversions and Automobile.cpp's Clamp that PC never called

**Job:** the second batch of fmv's pass over src/Game/Vehicles/' FAKEMATCH tags (the first is PR #3942, with the
journal entry 2026-11-23-1330-fmv-*): the original's form with evidence, landed only where it keeps the bytes.

## Notes as I go

- *#3818, CBike::ProcessControl (6b9250), the two steering-lock conversions: LANDED, written out.* libGTASA puts
  each conversion's multiply and divide at one column right after the `/` (2548:59, 2890:34). Maths.h's
  `DEGTORAD(x) ((x) * PI / 180.0f)` is 14 bytes off: its `(x)` round a lone load is a bracket cl 13 gives a node of
  its own. A file-local `#define DEGTORAD(x) (x * PI / 180.0f)` matched at every DEGTORAD of the file. The maintainer's
  ruling on #3947: no file-local macro. The devs wrote the conversion into the code there rather than using the
  define, and that isn't a FAKEMATCH. So the two sites are `(pHandling->fSteeringLock * PI / 180.0f)` in place, with
  a plain comment and no tag. The file's other sites (221, 2406/2407, 2724) keep Maths.h's DEGTORAD, and whole-file
  try-func has 0 failed.
- *#3464, CAutomobile::ProcessControlInputs (fSteer), CMaths::Clamp: an (RV) note.* cl 13 writes out a copy of every
  inline a unit calls (lnk5, 0537), and Clamp's is 45 bytes (`fld [esp+4]; fcomp [esp+8]; fnstsw; test ah,5; jp; fld
  [esp+8]; ret; ...`, from a scratch unit). The original's .text has no such body anywhere: not the exact bytes, and
  none of the functions.csv rows of 80 bytes or less that read three stack floats is a clamp (all 26 read). CMaths::Min
  (404330) and Max (420800) do have copies. So no PC unit called Clamp, and libGTASA's Clamp at 8424 is mobile's text.
  The search found something else in passing: dummy_4EEA80 (AESmoothFadeThread.cpp) is CMaths::Eq's body,
  `fabs(a - b) < eps`.
- *#3464, CWaterLevel::TestLineAgainstWater (6e61b0), fabsf.* libGTASA has one CMaths::Abs record (1583), at the
  tagged site, and none at the other two penetration points: they're the same `fabs(StartCoors.z)`, and clang reuses it.
  Under cl 13, CMaths::Abs at any of the three sites fails (0x5f7, 0x5fb or 0x60b bytes against 0x5f0; all three
  0x5f7). Tag stays.
