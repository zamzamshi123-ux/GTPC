# 2026-11-07: TaskBasic.cpp, CTaskSimpleStandStill to CTaskSimpleDrownInCar

**Done:** part of #239 (`Game/Task/TaskBasic.cpp`, 507 functions), taken as a contiguous run of whole classes:
`CTaskSimpleStandStill`, `CTaskSimpleOnEscalator::ProcessPed`, `CTaskSimpleSetStayInSamePlace`,
`CTaskSimpleSetKindaStayInSamePlace`, `CTaskSimpleDuckToggle`, `CTaskComplexBeStill`, `CTaskSimpleDie`,
`CTaskSimpleDieInCar`, `CTaskComplexDieInCar`, `CTaskSimpleDrown` and `CTaskSimpleDrownInCar` (`62f310`..`62ff70`, with
their clones, deleting destructors and the virtuals cl emitted later in the file). All 69 matched, from Android's source
with five changes the asm asked for.

**Learned:** see this time's files in `docs/symptoms/`: a whole-`eax` bool return from an `&&`, a switch case that only
sets NULL changing the compare tree, a float passed on through a named local, and where PC's die tasks differ from
Android's. The vtables' `CTask_86DD50`-style placeholders are `CTaskSimpleSetStayInSamePlace` (task type 204, sets bit 21
of the ped flags), `CTaskSimpleSetKindaStayInSamePlace` (276), `CTaskSimpleDieInCar` (214), `CTaskComplexDieInCar` (215),
`CTaskSimpleDrown` (213) and `CTaskSimpleDrownInCar` (216).

**Decided:**
- `CTaskSimpleStandStill`'s and `CTaskSimpleDie`'s vtable labels (`?clone@...`, `?getId@...`, `?makeAbortable@...`,
  `CTaskSimpleDie__clone`, `__getId`) were renamed across `asm/` to Itanium names, as the name check reads them as names.
  `?makeAbortable@CTaskSimpleStandStill` is `4b8690`, in Events.cpp's range, and its asm was touched only for the label.
- The deleting destructors of `CTaskSimpleStandStill`, `CTaskSimpleSetStayInSamePlace` and `...KindaStayInSamePlace`
  (`637480`..`6374c0`) are TaskBasic.cpp's, but `config/functions.csv` files them under `savegame_overlay.cpp` (#219),
  which is claimed, so they stay in asm. `CTaskComplexBeStill`'s inline copies (`5f6680`..`5f6700`) are another file's.
- `TaskSecondary.h` is #924's whole file (its `CTaskSimpleDuck` was needed), and #924's lines in `TaskTypes.h`,
  `AnimManager.h`, `TaskAttack.h`, `Ped.h` and `PedIntelligence.h` are copied as they are, so the two merge cleanly.
  `PedIK.h` has Android's flag enum, and `PedIK.cpp`'s guessed one went (same values, same code).

**Next:** the rest of the chunk is free, from `CTaskComplexDie` (`630040`) on, and `5f6710`..`5f6930`.
