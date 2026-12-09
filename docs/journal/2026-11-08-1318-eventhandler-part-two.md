# CEventHandler, part two

#88, after #919. 43 more functions match: the event dispatcher (`ComputeEventResponseTask`), `HandleEvents`,
`SetEventResponseTask` and 40 response functions.

- The dispatcher's jump table names every placeholder: each event type's case calls its response, so the `sub_` labels
  took Android's names from it. `004b9400`'s label said `ComputeDeadPedResponse`, but it's the `EVENT_DEATH` case and its
  body is Android's `ComputeDeathResponse`; `sub_4b9470` is the dead ped one. The label was renamed.
- `sub_4b8ce0` and `sub_4b92b0`, filed under Events.cpp (#36, still partly claimed), are `ComputePlayerCollisionWithPedResponse`
  and `ComputeObjectCollisionResponse` by the same table. So are the inline copies of `CTaskComplexUseClosestFreeScriptedAttractorRun`
  and `Sprint` (`4b8790`-`4b8900`) and `CEventHandlerHistory::GetCurrentEvent` (`4b8ca0`) this file's. Left where they are.
- Inline vtables (`CTaskSimpleSay`, `CTaskSimpleOnEscalator`, the scripted attractor tasks) failed the name check against
  `?clone@...`/`?getId@...` labels: renamed to the Itanium names, the same ones the open TaskBasic PRs use.
- PC's forms differ from Android's in places: direct `m_nPedState` store in the revive response, the seek task's own radii
  for the chase response, `pHandling->AnimGroup + ANIM_VEH_STD == ANIM_VEH_COACH` for Android's group 15, no mobile
  settings test in the vehicle damage response, type tests in place of `switch (GetType())`, and some conditions in
  another order (in the code's comments).
- Many task classes came from open PRs' headers (TaskBasic parts 5-7, TaskGangs part 3, TaskGoTo part 5, TaskCar part 4,
  PedIntelligence parts 3-4), copied as they are there.

Left in asm: the knock-off-bike and damage responses and `sub_4bf9b0`, which only the damage response calls (Android's
`ComputePersonalityResponseToDamage`, likely; not renamed). They need `CEventKnockOffBike`'s helpers and
`CPedDamageResponseCalculator`, among Events.cpp's functions still claimed in #36. Also the dragged-out-car, ped-ped,
ped-player, building and vehicle potential collision responses, the threat response, `sub_4bc470`, `sub_4BC4A0`, and the
three unreferenced functions after `ComputeEventResponseTask(const CPed &, ...)`, which stays a draft.

Next: the building collision response needs `CTaskComplexWalkRoundBuildingAttempt`'s two constructors,
`CTaskComplexMoveBackAndJump` and `CEventBuildingCollision`'s helpers; the others need their tasks declared the same way.
