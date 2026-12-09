# Peds and Task inline copies, from drafts compiled in the matching build

## Done

- 41 functions matched, all inline copies in the runs ahead of their files' code:
  - PedIntelligence.cpp: `CEventPedCollisionWithPlayer`, `CEventPlayerCollisionWithPed` and `CEventAcquaintancePedLike`
    (ctor, dtor, `GetEventType`, `Clone`/`CloneEditable`, scalar dtor, and the last one's `GetEventPriority`), with
    `ScanForCollisionEvents` (604500) and `AddAcquaintanceEvent` (606ba0) left compiled as drafts; then
    `CTickCounter`'s constructor, `SetPeriod` and `SetCount`, `CVector2D`'s unary minus and two other getters.
  - 10 getters and setters in Ped.cpp, PopCycle.cpp, TaskBasic.cpp, TaskGoTo.cpp, TaskSecondary.cpp and cover.cpp that
    the matching build already emitted.
  - 9 more that one draft each emits, so those drafts are compiled now too (comment on each): Ped.cpp
    (ProcessEntityCollision), PedAttractor.cpp (RestoreStuffFromMem), PedGeometryAnalyser.cpp, PedGroup.cpp,
    TaskAttack.cpp (three), TaskBasic.cpp and TaskCar.cpp.
- Every draft of the area was also tried with the file's other drafts compiled (alone, all above, all): none changed.

## Learned

- `docs/symptoms/2026-11-11-1551`: drafts compiled in the matching build emit copies only they use, and how the
  getters were tied to their files.
- Most of these copies are listed in `functions.csv` under the file before the one that emits them, so the issue a copy
  is on can be someone else's chunk.

## Left

- 18 more compared clean the same way but are listed under units claimed by others, so they're left for them:
  5deb30, 5deb60, 5deb70, 5deb80, 5ff2d0, 5ff2e0, 5ff3b0, 5ff880, 5ff920 (Events.cpp), 5de980, 5de9f0 (audio units),
  658680 (TaskCollisionResponse.cpp), 68b590, 68b5b0, 68b5c0, 68b5d0, 68b5e0, 68b610 (TaskPlayer.cpp). Their emitters
  are Ped.cpp, PedIntelligence.cpp, TaskEmergencyServices.cpp and TaskPolice.cpp (68b610 needs TaskPolice.cpp's
  draft at 974 compiled).
- The drafts themselves: none closer. Term orders for IsApproachable's dot product (all 48), the radius access forms in
  IsPathToDoorBlockedByVehicleCollisionModel, Android's StealthKill and DestroyCarArmed shapes, and CalcTargetPos's
  switch and FromSubtract were tried and didn't help.
