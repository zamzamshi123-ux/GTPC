# Near-miss drafts, tier 3b (Task, Audio, Peds, Event, 0.80-0.90)

## Done

- `CTaskComplexCarSlowBeDraggedOutAndStandUp::CreateNextSubTask` (6488f0, #255): TASK_COMPLEX_LEAVE_CAR and
  TASK_SIMPLE_CAR_SET_PED_OUT as two cases with their own copies of the body. Found by a sweep of case orders and forms
  (120 + 216 variants); only the split cases matched.
- `CTaskComplexWalkRoundObject::CreateNextSubTask` (657220, #257): the GO_TO_POINT case first and CreateSubTask (inlined,
  with its `new`s) for each route task give the EH states (3 for the GoTo, 6 in all with two TASK_FINISHED cases); each
  hit side in its own local gives the registers.
- `CTaskComplexWalkRoundObject::CreateFirstSubTask` (657380, #257): Android's form, the running time as the default the
  walking one overrides, the minimum distance as an if/else-if chain, FromSubtract for the second vector, the heading
  limited in its own statement, and `min_dot` a local static (symptom file of the same time).
- `CTaskComplexWalkRoundBuildingAttempt::ComputeRoute` (657ba0, #257): `if (m_bIsHeadOnCollision) i -= 2; else i -= 3;`
  (the original's `sub 2`/`sub 3`) and no `== true`. Bracketing DotProduct/MagnitudeSqr (the coordinator's lead from
  #1830) changed nothing here.
- `CCarEnterExit::IsClearToDriveAway` (6509b0, #256): `vDir *= (fLength * 0.5f + 1.5f);`, from the parentheses search.

## Closer

- `CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` (66bd40): 41 -> 14 differing instructions with
  `else if (m_bDoor) return NULL;` before the `!m_bDoor` block.
- `CTaskComplexProstituteSolicit::ControlSubTask` (6669d0): #1045's `pPedAI->GetNearbyPeds()[i]` gives the out-of-line
  call; 1415 -> 695 bytes, the frame still 4 bytes short.
- `CPedAttractorManager::RestoreStuffFromMem` (5ef710): QT_SEAT's case ahead of QT_ATM's (27 -> 25).

## Left

639530 (3 bytes, the merged walk/default tail's push order), 5024d0, 65c1e0, 642ae0, 5f0360: tried forms are in their
comments. 612cd0 needs the three-argument IsSphereVisible inline in Camera.h (contested).
