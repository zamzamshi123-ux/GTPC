# CColSphere and CColPoint declare no constructor: the implicit ones give the same bytes and guards, and the original's emission order

Family: classes

**Symptom:** two rows in docs/decompiling.md once said to give `CColPoint` and `CColSphere` an empty inline
constructor. One was for CBike::ProcessEntityCollision's static `CColPoint` array, built through the vector
constructor iterator. The other was for CCollision::ProcessColModels's guard bits for its `CColSphere` arrays. Both
rows predate `CVector() {}` (src/Game/Maths/Vector.h:11). `CColSphere() {}` came in with #1061 and `CColPoint() {}`
with #1112, both at a time when CVector had no constructor (hin). With CVector's constructor, a class with a CVector
member has a non-trivial implicit constructor anyway. The declared empty ones then cost something only in emission
order: under cl 13 a user-declared constructor makes no unit wait (R1), while an implicit one holds its first user
(R3, [11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)).

**Try:** leave both classes without a declared constructor, as #4179 did (ColSphere.h:22-24, ColPoint.h:50-53).
Both decompiling.md rows now say so.

- **Evidence that the original declared none.** libGTASA's DWARF has no constructor DIE, declared or artificial, in any
  of its 133 copies of CColSphere (ColSphere.h:26) or its 87 copies of CColPoint (ColPoint.h:63). Android's headers
  have none either (aud77).
- **Same bytes, same guards.** With both constructors gone, every object's external and COMDAT symbols are the same
  (67,658, `??0CColPoint`, `??0CColSphere` and the `??_H` iterator included), and so are its 3,975 `$S` guard symbols
  (aud77). CBike's `static CColPoint aPedColPoints[32]` (Bike.cpp:2535) is still built through the iterator with the
  copy at 4217b0. ProcessColModels' `static CColSphere aSpheresA[128]` (Collision.cpp:2732) and aSpheresB still take a
  guard bit each.
- **The emission order the original has.** With the constructors implicit, each unit's first user waits, and
  libGTASA's definition order then gives the original's order (hin, ccs). World went from 3 to 0 and
  TaskCollisionResponse from 4 to 0, both in libGTASA's order. Events, PedIntelligence and TaskSecondary went from 1 to
  0 with no other change, and carctrl from 3 to 2. Weapon went from 2 to 0 in libGTASA's whole order: 183 single moves
  from ours reached only 5. The one move needed was the DB_ enum, taken down to DoDriveByShootings, its one user.
  #3750 went from 60 to 47. Camera.cpp's ConeCastCollisionResolve then gave a third witness (cm2): only the implicit
  chain `??0CSphere`, then `??0CColSphere`, puts it a pass later at 51a5d0. A trial `CColSphere() {}` put 8 of
  Camera's 221 out of place (aud78).
- **Where it got worse, the first user moved.** Under R3 one function per unit and class waits: the first user in
  definition order. hin's worse units each had a first user that the original has in place. In PedGeometryAnalyser,
  that was IsInAir (its `CColPoint colPoint;`) and ComputeRouteRoundEntityBoundingBox (its `CColSphere sphere;`). In
  script5 it was DrawDebugSquare. The fix there was definition order, not a constructor (imp). libGTASA defines no
  header function with a by-value CColPoint or CColSphere local or parameter (ccs, `fm/ccs/kit/dwhdrloc.py`). So the
  in-place users in PC come from definition order.
- **The payment.** Removing two declared constructors takes symbols out of every reader. 4e4840
  (CAEPedSpeechAudioEntity's LoadAndPlaySpeech) then failed at shift 0 only, and 5bd830 (LoadHandlingData) at 0, +1,
  +51 and +53..+63. #4179 paid it with two DWARF-only, undefined declarations in Placeable.h:
  `CSimpleTransform::SetTranslate(const CVector &)` (ours :33, libGTASA's :25) and
  `CPlaceable::SetOrientation(const CVector &)` (ours :97, libGTASA's :79). Android declares both. #4106 had removed
  them as its own payment. Every fragile function held at 0 (aud77).
- **CColBox stays implicit too** (hin). `CColBox() {}` frees World, but Planes goes from 0 to 2
  (FindPlaneCreationCoors, the first CColBox user, comes out early) and FileLoader_overlay from 0 to 1.
