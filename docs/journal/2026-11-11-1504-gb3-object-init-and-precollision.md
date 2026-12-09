# Two Object.cpp drafts, and four drafts closer

## Done

- `CObject::Init` (59f840, #59) matches. It was 27 instructions off: `SetType` comes before `m_pObjectInfo` (which
  gives the original's constant 1 in ebx through the collision block), `m_remapTxdIndex` and `m_pRemapTexture` are
  set before `SetNeverGoStatic(false)`, and the door test is `IsModelIndexADoor(...)` with no `== true`.
- `CObject::SpecialEntityPreCollisionStuff` (59fee0, #59) matches, with Android's two else-ifs for the attach and
  pool-ball cases. It's in config/rewritten.csv (patched), but it matches in full, so it's accepted as matching.
- `cTransmission::CalculateDriveAcceleration` (6d05e0, #282) stays a draft, from 41 instructions off to 6: Android's
  clamp macro with the comparisons constant first, and the product as one statement per factor. What's left is
  fMult's 1.0f, which the original stores through nFasterCheat's dead slot in two branches.
- `BreakObject_c::Render` (59e480, #203) stays a draft, from 36 instructions off to 3: an int32 alpha set in the
  branches and clamped by an `if`. The original's alpha is a uint8 (or cl, 0FFh; movzx), and every uint8 form moves
  the registers.

## Tried and left

- `FireOneInstantHitRound` (73af00), `CColTrianglePlane::Set` (411660), `DoTankDoomAiming` (73d1e0): an integer
  instruction the original schedules round an x87 one, the family of `2026-11-11-1230`. Nothing new moved them.
- `DoTrainGenerationAndRemoval` (6f7900): SetTrainSpeed's site scores weighted=49 against inlT=74. The shapes tried
  reach 55, and an extra `if` round the call 67 (details in #284).
- `SetBreakInfo` (59d7f0): the first loop's four base/index swaps don't move with indexing forms, pads or the other
  draft compiled.
- The -1412 idea (other drafts of the file compiled ahead) on FireInstantHitFromCar, DoTankDoomAiming and SetBreakInfo,
  each draft alone and with each other draft of its file: no change.

## Next

- `CWeapon::DoBulletImpact` (73b550) keeps eight locals in the dead homes of its four pointer arguments; the -1400
  symptom (a local set after an argument's last use shares its home) is where to start.
