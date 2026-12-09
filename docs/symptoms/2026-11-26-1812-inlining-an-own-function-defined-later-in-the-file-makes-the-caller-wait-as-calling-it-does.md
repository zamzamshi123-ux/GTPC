# Inlining an own function defined later in the file makes the caller wait, as calling it does

Family: calls

**Symptom:** a unit's object has no call from a function to a later one in the same file, yet under libGTASA's
definition order the function comes out a pass late. The relocations name only external callees, so the forward-call
rule
([11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md))
seems not to apply.

**Try:** count an inlined callee as a call. A function that inlines an own function defined below it waits as if it
called it. aud72's "callee late, caller early rules out inlining" is the same rule seen from the other side. mag found
it twice on df0888c19:
- **AECollisionAudioEntity.** mag tried libGTASA's definition order as a pure reorder of the 19 definitions (try-func
  on the unit: 0 failed, so the bytes are the same). The order, from libGTASA's lines, is InitialisePostLoading :71,
  ReportCollision :78, ReportBulletHit :278, ReportObjectDestruction :306, ReportGlassCollisionEvent :408,
  ReportWaterSplash(CPhysical*) :456, ReportWaterSplash(CVector) :556, Service to GetSurfaceHardnessVolumeOffset,
  PlayOneShotCollisionSound :745, PlayLoopingCollisionSound :855, PlayBulletHitCollisionSound :921, then
  UpdateLoopingCollisionSound :1000 to AddCollisionSoundToList :1116.
  - Pass 1 is the original's first 12 functions exactly (4da050-4daac0).
  - ReportObjectDestruction is now held. It inlines ReportGlassCollisionEvent (two calls in our text, main's
    AECollisionAudioEntity.cpp:554-555), which libGTASA defines after it. ReportWaterSplash(CPhysical*) comes out right
    after it, at the original's 4dae40, then PlayOneShot, PlayLooping and ReportCollision.
  - But PlayBulletHitCollisionSound comes out in pass 1, and so ReportBulletHit comes ahead of
    ReportObjectDestruction. The unit goes from 1 to 2 of 19, and the order wasn't landed.
- **StencilShadows.** GetStencilShadowDistSq and GetStencilShadowDistSq2 inline the held `CVector::Magnitude` record
  (main's StencilShadows.cpp:701, :720; their relocations name only GetColModel and TransformIntoWorldSpace), so they
  wait on it as well as on the out-of-line TransformIntoWorldSpace
  ([Magnitude's hold](2026-11-26-1812-the-original-held-cvector-magnitude-too-its-only-copy-4082c0-is-late-in-streamings-run-so-freeing-it-would-misplace-its-110-callers.md)).

So when a reorder leaves a function a pass late, list its inlined callees too, not only its relocations. The
`.cpp`-level form of this is cen2's "inline definitions in a .cpp count as forward callees" (TaskCar's StartBopping,
which inlines the later UpdateBopping, #4203).

**What's open in AECollisionAudioEntity.** With the Magnitude hold, ReportWaterSplash(CPhysical*) (main's
AECollisionAudioEntity.cpp:601, its Magnitude at :656) can only be in place if everything after it in the original is
held as well, PlayBulletHitCollisionSound included. The original has PlayBulletHitCollisionSound in pass 2, between
PlayLooping and ReportCollision. Its body (ours, :816, is Android's text) calls only external functions:
`CAEAudioUtility`'s two, `SurfaceInfos_c::IsAudio*`, `CAESound::Initialise`, `~CAESound` and RequestNewSound. It
inlines no own function, so no readable text found holds it. What held it in the original is the lead. Given that,
libGTASA's order gives the rest.
