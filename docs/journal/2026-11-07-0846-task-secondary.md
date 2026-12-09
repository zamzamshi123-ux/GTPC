# 2026-11-07: TaskSecondary

**Done:** 79 of #266's 107 functions match, from Android's `TaskSecondary.cpp`, with Android's serialisation left out of the header. 19
are drafts, most not yet worked through against the asm, as the chunk came second in a session and it was better to land what matched.

**Left in asm, no draft:** `dummy_691720`; `nullsub_102` (`69259d`), which is `DeleteDuckAnimCB`'s tail and tables, split off by
`functions.csv`; and `694690` to `694850`, seven functions from `nullsub_420` on, which weren't looked at beyond `6946f0`, labelled as a
seek calculator's function, so probably not this file's.

**Learned:** PC's `CanPedDuck` has no touch checks, and starts with a run test on the player. Android's carried-item drop on
`DropItemJustDown` is `ExitVehicleJustDown` here, and Android's `m_nPutDownTimer` isn't in this binary. `CTaskSimplePickUpEntity` and
`CTaskSimplePutDownEntity` have implicit destructors: declaring them writes the vtable, and the original only jumps to the base's.
`ANIM_STD_NUM` is 191 here. `692ff0` is `StartAnim`, not `ReleaseEntity`, which is `6916e0`. The anim ids and task types come from
Android's enums and were checked against the asm where they're used.

**Decided:** `PlayAnim` stays out of the `#ifdef`, as `FinishAnimHoldEntityCB` inlines it. `StartAnim` is recorded as a draft outside it
too, as it's 94 bytes off and nothing's been established about its callers.

**Next:** the drafts' comments say what's known. `CTaskComplexGoPickUpEntity`'s subtask functions and `CTaskSimpleDuck::ProcessPed` are
the biggest.
