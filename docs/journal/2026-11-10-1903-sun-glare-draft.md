# 2026-11-10: CVehicle::DoSunGlare as a draft

**Done:**

- `sub_6dd6f0` is Android's `CVehicle::DoSunGlare` (#22): its asm tests `bRenderScorched`, the up vector, the
  appearance and `CWeather::SunGlare`, builds four `CVector`s through the vector constructor and registers a corona per
  triangle pair. No caller references it in the asm. It's a draft 22 instructions off, all scheduling (listed in its
  comment); it's declared in `Vehicle.h` under `#ifdef NONMATCHING` for now.
- Two levers on the way: the corona offset written per component (`CVector(Length * ToSunVector.x, ...)`) is what got
  the `*` and the `+` inlined as the original has them, which also gave the original's frame (Android's
  `Length * ToSunVector` scored weighted 103 in the logging compiler and was called), and `TranglesDone` cleared at its
  declaration moves the `edi` push and clear to where the original has them (a symptom).

**Next:** the written-out product is a workaround that would want a FAKEMATCH issue if the function ever matches.
With #1537 and #1540, every Vehicle.cpp function of 0x400 bytes or more still in asm is a draft.
