# 2026-11-30: (mtask) magic numbers: the ped tasks, part 3: TaskGangs and TaskPartner (#4501, part of #4452)

## Done

- `TaskGangs.h`: 155 defines (the gang leader's idles, follower, hassles with `HASSLE_POS_*` and the hassle types
  `GANG_HASSLE_*`, stare, signal, lean on a car, pass an object, join respond, prostitute); 235 sites.
- `TaskPartner.h`: 51 defines (the partner steps and sequences, chat `CHAT_*`, walk alongside, wait, couples
  `COUPLE_*`), two of them sizing `m_idString` and `m_animString`; 86 sites.
- Existing names: `PFGRAPH_PEDS`, `WANTED_LEVEL1`, `(int32)CPedGroupMembership::MAX_NUM_MEMBERS` (cast back, as it's a
  GetRandomNumberInRange argument) and `CTaskComplexWander::WANDER_TYPE_STANDARD`.
- The follower's anim speeds (0.0125f, 0.85f, 0.013f) are the values Android's TaskPartner.cpp keeps in the locals
  fSpeedInc, fMinSpeed and fSpeedEqual; the defines' comment says so.
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- Left: blend deltas and the IK calls' blend arguments; `PIMP_CHEAT`'s file copy; the `m_FrameCounter & 0xf == 0`
  line its comment quotes; the wander directions `(0, 8)` (TaskGoTo's); the move blend ratios 0..3; the prostitute's
  `* 50.0f`, `0x7fffffff / 4` and `& 0xffff` forms its comments explain; CTaskSimpleHoldEntity's orientate flag 16
  (TaskSecondary's).
- Could use these names next: EventHandler.cpp's hassle type 0 (`GANG_HASSLE_EYE_UP`) and Vehicle.cpp's hassle
  positions (`HASSLE_POS_*`).
