# ga4: four TaskBasic.cpp drafts and ComputeEventSourceType from their return layouts

## Done

- 635640 `CTaskSimpleWaitUntilAreaCodesMatch::ProcessPed`: an early `return true` for no target, the rest in an `else`
  and the area test as `==` with its own `return true` (FAKEMATCH #1746). All 12 combinations of those three and the
  bInVehicle polarity were compiled; only this one matches.
- 6301e0 `CTaskComplexDie::CreateNextSubTask`, 632940 `CTaskComplexWaitForBus::CreateNextSubTask` and 638d30
  `CTaskComplexUsePairedAttractor::CreateSubTask`: Android's form with the result set to NULL again before the `break`
  of the case that doesn't set it (FAKEMATCH #1751). The Die draft is compiled now; WaitForBus already was.
- 4abac0 `CEventSource::ComputeEventSourceType` (EventSources.cpp, #86): the same with an int, an else-if chain of
  assignments and the no-ped `else` storing EVENT_SOURCE_UNDEFINED again (#1751).

## Learned

- `docs/symptoms/2026-11-11-1708`: a NULL stored again before a `break` keeps the result's register, while the cases
  return directly.

## Left

- The NULL-store sweep (every area draft with a NULL/false/0/-1 local, the store added before each `break;`) found
  nothing more.
- 6488f0 `CTaskComplexCarSlowBeDraggedOutAndStandUp::CreateNextSubTask`: 32 combinations of assigning or returning in
  each case, with and without a `default:` storing NULL; the closest is the draft's own (5 instructions).
- 691320 `CTaskSimpleAffectSecondaryBehaviour::ProcessPed`: 23 forms of Android's bReturn stored and returned at each
  end; cl folds it every time, as it is only ever given constants.
