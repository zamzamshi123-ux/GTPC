# 2026-11-24: six unused-local pads written as named constants (fmb)

**Done.** FAKEMATCH cleanup step 2 (maintainer, 2026-11-24: "right bytes and readable code are enough"): the kept,
unreadable pads of unused locals, rewritten in a readable form with the same bytes.

Six pads go, each replaced by named `const` locals that the function now uses where it had the literal:

| site | was | now |
|-|-|-|
| CPad::StartShake_Train 53fa70 (#2518) | `Int32 nUnused = 0;` | `fShakeRange` (the 70 m range, in the test and the frequency) |
| CPed::KillPedWithCar (#2518) | `Int32 nUnused = 0;` | `fCarriedSpeedMult` (the 0.9 share of the car's speed, three sites) |
| CPhysical::ApplyCollision (#1153) | three unused ints | `fSteepNormalZ`, `fSteepForceMult`, `fRelVelSqr` |
| CBike::ProcessControl 6b9250 (#2345) | eight unused ints | eight named limits (ground normal, side stand, still and stopped speeds, tyre temperature, wheelie limit, upside-down dot, burnout gas) |
| CCarCtrl::PickNextNodeRandomly 42de80 (#3014) | five unused ints | `MinLanesForTurnsOnly`, `DeliveryWaitTime`, `LongLinkSqr`, `MinLaneChangeCounter`, `MinTimeToGetToNextLink` |
| CRunningScript::ProcessCommands1200To1299 48b590 (#2351) | eight unused ints | `NoGroundZ`, the label lengths, the corona's range and fade speed, the node search distance, the stand-still task's time and blend |

#1153, #2345, #3014 and #2351 have no tags left. #2518 keeps Heli.cpp's five incremented locals.

## Why it works

A `const` local counts as one symbol where it's declared, like the unused int it replaces, and cl folds its value into
every use, so the function's code is the literal's. The windows the tags recorded hold for them: a sweep of
`const float cPadN = 1.0f;` pads gave the same windows as the int pads (5 to 13 in PickNextNodeRandomly, 8 to 10 in
the script function).

Not every use folds the same way. Measured in CBike::ProcessControl, a named constant in a comparison, a store, a call
argument, `MAX`, an integer `+` or `& 3) + n` gives the literal's bytes, but one in a float product (`0.008726646f *
CTimer::GetTimeStep()`), a negated comparison (`> -fMax`), a `CMaths::Pow` argument or a sum moved the x87 order 6
bytes at +2ca7, and `16.0f * 16.0f` written as `LongLinkLength * LongLinkLength` was off in carctrl where one
`LongLinkSqr = 16.0f * 16.0f` isn't. So each constant here is used only where it folds.

## Left

- Heli.cpp's five incremented locals (#2518): plain valued pads of 1 to 8 (the tag's sweep) and 1 to 14
  `const` locals don't match; the increments do something a declaration doesn't.
- train.cpp's 20 (#2101), Planes.cpp's 10 (#2371), CustomRoadsignMgr's 39 incremented floats (#2671) and carctrl's 11
  with an increment (#2104): the functions don't have that many constants a name would make clearer (Planes' are
  macros already).
- The scratch kit (logging copies with substitutions, try-func with substitutions, const-pad sweeps) is in
  ~/.cache/gtasa-maintainer/fmb/.
Symptom: [2026-11-24-0558](../symptoms/2026-11-24-0558-a-named-const-local-pays-a-pad-of-unused-locals-where-it-folds.md).
