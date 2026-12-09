# CCam::Process_AimWeapon and Process_FollowPed_SA

## Done

- Both written from Android's source with PC's input code read off the asm, and recorded as drafts (#26):
  - `Process_AimWeapon` (521500): every instruction is the original's but two (AlphaSpeed's blend has its products the
    other way round, and one `fstp` is scheduled before a test); the rest of the 2381 differing bytes are float locals
    one stack slot off. Three to six dead `int` locals at the top give the original's slots and leave 20 bytes.
  - `Process_FollowPed_SA` (522d40): the frame and the instructions are the original's from the start to the BetaSpeed
    blend; after it ours keeps the constant 0 in edx through the mouse code, where the original stores immediates and
    zeroes ecx in each fade-in arm (1255 bytes).
- Their globals are defined as Android has them (AIMWEAPON_SETTINGS, PEDCAM_SET, the ACQUIRED_FREEAIM statics, the
  swim and jetpack tweaks, vecPedPosEst/Trend), with alias rows; `CWeapon::ms_fExtinguisherAimAngle` is declared only
  under NONMATCHING, as the declaration moves PedGroup.cpp's 5f8467.

## Learned

- Four symptoms (2026-11-11-1615 to 1618): a chained member-and-local assignment takes its own stack slot; a member
  store between an address-taken local's store and its use reloads the local; `((FOV / 80.0f) * k)` keeps the two
  constants apart and shares the scale; a clamp written as statements on a local sizes the frame.
- The shared mouse arm of Process_Rocket, 1rstPersonPedOnPC and FollowPedWithMouse is still open. AimWeapon's
  mouse arm (scale first, then each stick) matched with the constant bracketed with its factor,
  `(mouse.y * 4.0f) * fFOVScale * accel`, but those three compute both sticks before the scale; dead-local counts and a
  greedy parenthesis search (#1706's) left Rocket and 1rstPersonPedOnPC unchanged, and FollowPedWithMouse only moved
  its difference elsewhere.

## Next

- AimWeapon: a natural reason for the extra locals' count (Android's dead locals?), then the AlphaSpeed blend.
- FollowPed_SA: what makes the original materialise 0 in a register only at the fade-in arms.
