# 2026-11-09: CAEAudioEnvironment::GetPositionRelativeToCamera as a draft

**Done:** `GetPositionRelativeToCamera(CVector *, CVector *)` (`4d80b0`, #112) is a draft, from Android's source. With no
player, the original loads `AE_MIN_MIKE_DIST_TO_PLAYER` for the distance (`unk_8ac268`, the same global it then subtracts)
where Android has a literal `0.5f`, so the draft does that. The three mike globals are `unk_8ac264` (boom length),
`unk_8ac268` (minimum distance) and `unk_8ac26c` (first-person pullback), in declaration order.

**Learned:** the original keeps the mike position on the x87 stack across the end of the `switch`, with the two cases
merged only from the first dot product's second add. Android's form copies `MikePosition` from the operator's temporary
through memory, which makes the frame 12 bytes bigger. Writing all of it out in each case, with `CVector MikePosition = ...`
initialised in place, gives the original's frame and its first case byte for byte up to the mike position, but then cl
merges the two cases from there on. A member-wise `CVector::operator=` (tried and reverted, as it's in every unit) and
`MikePosition = pos; MikePosition -= ...` were further off.

**Next:** the other functions listed in #112 look like `CAEAudioHardware`'s, and are left for that chunk.
