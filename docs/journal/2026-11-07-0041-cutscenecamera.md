# 2026-11-07: cutscenecamera.cpp

**Done.** `CCam::Process_FlyBy` (5b25f0, #212) is written from Android's source and recorded as a draft: everything matches
but two stack slots (6 bytes), the subtraction's temporary in the tail. `CCam` got a partial declaration in `Camera.h`
with the members it uses, `CCamera` its cutscene ones (`m_bcutsceneFinished`, `m_bStartingSpline`,
`m_fPositionAlongSpline`, `m_arrPathArray`) and `Vector.h` a declaration of `CrossProduct`.

**Learned.** Three differences from Android's source came from the asm: the angle for `Up` is one expression (Android
stores it back in `RollValue`, whose address is taken, so it goes through memory here), the vector paths' last-point markers
are `(n - 1) * 10 + 1`, and the time step needs a local to keep its two multiplications. The `else if` has to stay, or the
tails don't merge. See `docs/symptoms/2026-11-07-0041-*`.

**Decided.** `sub_5B2AA0` (a bit getter) and `sub_5B2AB0` (a constructor that only constructs a `CBoundingBox`) stay in asm:
nothing calls them and Android's file has nothing like them, so they're probably `ColAccel.cpp`'s used inlines.
`FindSplinePathPositionVector`, `FindSplinePathPositionFloat`, `CCamera::DeleteCutSceneCamDataMemory` and
`CCamera::LoadPathSplines` are this file's in Android but are filed under `Game/Objects/CutsceneObject.cpp` (#211) as
`sub_5b2090`, `sub_5b2330`, `sub_5b24a0` and `sub_5b24d0`; they're left to that chunk, with `Process_FlyBy` calling the
first two by Android's names through aliases.

**Next.** The slot difference, then accepting `Process_FlyBy`; moving the four functions above into this file.
