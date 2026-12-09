# 2026-11-07: the rest of TaskEmergencyServices.cpp from source (#53)

**Done**: `CTaskSimpleGiveCPR`, `CTaskComplexTreatAccident`, `CTaskComplexMedicTreatInjuredPed`, `CTaskComplexDriveFireTruck`,
`CTaskComplexUseSwatRope`, `CTaskComplexUseWaterCannon` and `CTaskComplexExtinguishFireOnFoot` match, with no drafts and no FAKEMATCHes:
85 functions and their funclets. That counts `CTaskComplexWander::GetTaskType` (`460cd0`), `CTaskSimpleAbseil`, `CTaskComplexWanderMedic`
and the head of `CTaskSimpleGiveCPR`, which `config/functions.csv` puts in `savegame_overlay.cpp` but which only exist because this
file uses them. They're recorded under this source, and the csv is unchanged.

**Learned**: PC has no `Serialize`, so the vtables are shorter than Android's. PC's tasks also go through `TASK_FINISHED` where Android
returns NULL, with a `case` for it in each `CreateSubTask`. The `CTask_86F4C8__*` labels and their like need renaming and then a full
`build.py` before the name check can see the new names. PC computes distances with `CVector::FromSubtract` here, not `operator-`.
`CTask_86FE84__m2C` and `__m30` are `CTaskComplexWanderMedic`'s: no vtable at `86FE84` refers to them.

**Decided**: `CTask_86F690__*`, `sub_65B2F0` and `sub_65B310` stay in asm. `86F690` is a wander of type 6, which Android has in
`TaskFlee.h`, and its `Clone` and scalar destructor are in `TaskFlee.cpp`'s chunk (#258), so they belong there.

**Next**: nothing here, besides those seven for #258.
