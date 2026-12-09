# The original held CVector::Magnitude too: its only copy, 4082c0, is late in streaming's run, so freeing it would misplace about 110 callers

Family: tools

**Symptom:** a function that calls or inlines `CVector::Magnitude` is held to the end of its unit, and the original has
it in place. AECollisionAudioEntity's ReportWaterSplash(CPhysical*) and StencilShadows' two GetStencilShadowDistSq
were left that way (cen2's census, pcw). Our Vector.h holds Magnitude by imp's R2
([11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)).
The in-class Magnitude calls MagnitudeSqr, which is declared in the class and defined after it (main's
Vector.h:26-30 and :185-188, libGTASA's Vector.h:28 and :176). It looks as if PC's Vector.h must have been different.

**Try:** read the original's copy of the inline, not its callers (mag, on df0888c19). LINK keeps one COMDAT, so the
original has one out-of-line copy of each: `CVector::Magnitude` at 4082c0 and `CVector::MagnitudeSqr` at 406da0. Both
lie in streaming.cpp's run (config/matched credits 4082c0 to ColSphere.cpp, but the address is inside streaming's run).
- MagnitudeSqr is among the head copies, in Vector.h's after-class order: `CVector(float,float,float)` 406d20,
  Magnitude2D 406d50, `operator-=` 406d70, MagnitudeSqr 406da0, then `CCamera::GetMatrix` 406dc0.
- Magnitude is late. It comes after the held template records (CLinkList and CLink at 408160-408270, CPool's GetSize
  and GetSlot at 4081a0-4082a0). The CTxdStore and CModelInfo copies follow it, and pass 2 starts at InitImageList,
  4083c0. Our streaming.obj emits the same sequence, with Magnitude at #168, after the templates.
- With MagnitudeSqr defined ahead of Magnitude, or Magnitude defined after the class, the copy would be at the head,
  near 406d50 or 406dc0. So the original's order fits only an in-class Magnitude calling an after-class MagnitudeSqr.
  That is libGTASA's layout, and ours.

mag's Vector.h trials (full build, `link7.py --compare`, pco's score.py; base 37 in 26 objects, own plus copies 1123,
P copies 48):

| Vector.h | build | link7 | own+copies | P | `.rdata` objects in place |
|-|-|-|-|-|-|
| base: Magnitude in the class, MagnitudeSqr after it | matches | 37 in 26 | 1123 | 48 | 309/333 |
| t1: MagnitudeSqr's body in the class, ahead of Magnitude | matches | 148 in 56 | 1239 | 50 | 305/333 |
| t2: MagnitudeSqr's body in the class at its declaration, after Magnitude | matches | 37 in 26 | 1125 | 49 | 309/333 |
| t3: Magnitude defined after the class, after MagnitudeSqr | matches | 148 in 56 | 1237 | 49 | 305/333 |

- t1 and t3 free the hold. AECollisionAudioEntity goes from 1 to 0. StencilShadows stays at 2, because its out-of-line
  call of TransformIntoWorldSpace still holds it. But about 110 functions that are in place today come out early, in
  36 other units: carctrl 2 to 21, Camera 0 to 16, Collision, TaskGoTo and Weapon 0 to 7 each, pickups 0 to 5, and
  more. The original held those callers too. That is game-wide evidence for the hold.
- t2 keeps the hold (R2: Magnitude still calls a member defined further down the class). Its only effect is that
  MagnitudeSqr's copy leaves its place.
- No count broke. t1 and t3 move `.rdata`, though: only 19 symbols of the 0003 section are at the original's address,
  against 277 in the base.

So the three held callers wait for a reason inside their own units, and Vector.h stays as it is.
- In our StencilShadows.obj, GetStencilShadowDistSq and GetStencilShadowDistSq2 *inline* Magnitude (main's
  StencilShadows.cpp:701 and :720). Their relocations name only GetColModel and TransformIntoWorldSpace, so they are
  held both by inlining the held record and by the out-of-line call.
- For AECollisionAudioEntity, libGTASA's definition order nearly explains the original
  ([inlining a later function](2026-11-26-1812-inlining-an-own-function-defined-later-in-the-file-makes-the-caller-wait-as-calling-it-does.md)).

Kit: zsrv's scratch `~/.cache/gtasa-pc/fm/mag/kit` (trial.sh, runtrials.sh, callers.py `REPO SYM`: each unit's copy
index of SYM and its out-of-line users). The Vector.h variants are in `fm/mag/hdr/` and the logs in `fm/mag/logs`.
