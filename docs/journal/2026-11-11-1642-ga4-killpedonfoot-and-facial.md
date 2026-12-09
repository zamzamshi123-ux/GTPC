# ga4: CTaskComplexKillPedOnFoot::CreateFirstSubTask and CTaskSimpleFacial::ProcessPed

## Done

- 62b490 `CTaskComplexKillPedOnFoot::CreateFirstSubTask` (TaskAttack.cpp, #254) matches: a second `pPlayerPed &&`,
  CreateNextSubTask's form of that term, keeps `CPedType::IsGangType` a call (weighted 71 to 125 against inlT 74).
  FAKEMATCH #1731.
- 692e80 `CTaskSimpleFacial::ProcessPed` (TaskSecondary.cpp, #266) matches with the last `pAnim` test turned round and
  everything after the talking branch in an `else`. FAKEMATCH #1736.

## Learned

- `docs/symptoms/2026-11-11-1642`: a repeated test cl folds away still raises the weight of a call after it.
- `docs/symptoms/2026-11-11-1642`: the `else` for a shared return can need a turned test as well.

## Left

- Every draft of Peds, Task, Event and Ragdoll was compared again, and those whose call counts differ were looked at
  for inline weights: the rest are far from `inlT` (5e0820 needs x5.3, 606ba0's constructor is at 385, 6669d0's and
  614720's callees aren't scored) or differ in registers or layout, not in a call.
- 63a690 `CTaskComplexEnterCar::GetCameraAvoidVehicle`: 9 more return layouts, all the same 7 instructions.
- 4abac0 `CEventSource::ComputeEventSourceType`: assignments of the player type to a local returned at the end got
  the prologue (`xor ebx, ebx` before the first call), but not the constant returns.
