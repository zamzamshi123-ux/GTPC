# 2026-11-09: cTransmission::InitGearRatios (#282)

**Done:** `InitGearRatios` (6d0460) matches with Android's `fIntermediate` local, the form the draft's comment said was
right but for popping it in the else arm. It no longer differs with today's headers and the rest of the draft
unchanged; nothing was tried beyond putting the local back.

**Tried:** `CalculateDriveAcceleration` (6d05e0) once from Android's source as it stands (with PC's `(1 - 0.75)` gear
fraction and the `MAX(0.1f, MIN(1.0f, ...))` clamp): 0x40a bytes against 0x3e0, further off than the draft (0x3ac,
482 bytes differing), so the draft stays as it was.

**Left:** CalculateDriveAcceleration, a draft, with what differs in its comment.
