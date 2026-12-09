# 2026-11-07: CTaskComplexPresentIDToCop from source (#53)

**Done**: all 10 functions of `CTaskComplexPresentIDToCop` match, with their funclets.

**Learned**: PC's `ControlSubTask` calls `CreateSubTask(TASK_FINISHED)` where Android returns NULL. `CreateSubTask` has a case for
`TASK_FINISHED` that sets NULL again. `CTaskSimpleHandsUp`'s constructor is inline, with the name `"HandsUp"` passed through.

**Decided**: the rest of the chunk stays free. `CTaskSimpleGiveCPR`, `CTaskComplexTreatAccident`, `CTaskComplexMedicTreatInjuredPed`,
`CTaskComplexDriveFireTruck`, `CTaskComplexUseSwatRope`, `CTaskComplexUseWaterCannon` and `CTaskComplexExtinguishFireOnFoot` need
`CInterestingEvents`, `CEventRevived`, `CAccidentManager`, `CTaskComplexDriveToPoint`, `CTaskSimpleCarDrive` and more declared first,
so they're better done once #734 and #773 are on `main`. `TaskTimer.h` and `TaskAnims.h` start from #734's.

**Next**: the labels `CTask_86F4C8__*` and so on need the same renaming as `CTask_86F544__*` before each of those classes will pass.
