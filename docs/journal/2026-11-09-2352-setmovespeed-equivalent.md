# CPhysical::SetMoveSpeed, gamelogic.cpp's copy, as equivalent (#6)

**Done:** `CPhysical::SetMoveSpeed` (441130, labelled `CPhysical__setSpeed`), the inline copy gamelogic.cpp emits, is
recorded as equivalent. The crack moved it and reassembled each `[esp]` access in the 3-byte form, where cl's has a zero
`disp8`; nothing else differs (symptoms, `a-moved-functions-short-esp-form-is-equivalent`).

**Next:** the `CBoundingBox::CBoundingBox` draft (`40faf0`, #14) differs the same way and is moved too, so it can be
recorded as equivalent; #14 is claimed, so it's left to its claimer.
