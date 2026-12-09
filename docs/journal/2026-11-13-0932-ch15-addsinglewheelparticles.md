# 2026-11-13: ch15, Vehicle.cpp: CVehicle::AddSingleWheelParticles matches

**Done** (#22)

- `CVehicle::AddSingleWheelParticles` (6de880) matches, from 24 bytes: brackets round vel.z's right-hand side in the
  WS_SPINNING case (FAKEMATCH #1766), Android's `+ 0.0f` back in it, and `fSusRatio >= unk_871d94`, a file constant
  the original reads its 1.0f from. Its `#include "../Renderer/skidmarks.h"` and the constant are now outside
  `#ifdef NONMATCHING`; the build still matches with them, so nothing after them in Vehicle.cpp flipped.
- `CVehicle::DoVehicleLights` (6e1a60): claimed and released untouched. `FlyingControl`, `CTrain::ProcessControl` and
  `CAnimManager::LoadAnimFile` weren't started.

**Learned**

- The three stores were one cycle late because the store before the call shared the call's cycle; a pseudo-instruction
  in that cycle moves the call and the stores with it (docs/symptoms/2026-11-13-0932-stores-after-a-call-*).
- `is at both A and B` for a literal can be a constant of the file (docs/symptoms/2026-11-13-0932-a-constant-at-both-*).

**Decided**

- The function is in config/rewritten.csv as patched (its first six bytes), and cl's bytes are the compact exe's
  throughout, so it's accepted as matching.
- The constant keeps its label as its name: Android has none for it.

**Next**

- DoVehicleLights: ch11's note stands (dotProd's bits in ebx inside the two inlined DoHeadLightEffect(1, ...)).
