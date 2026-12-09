# 2026-11-06: CAtomicModelInfo and CDamageAtomicModelInfo from source

**Done.** 21 of 36 functions of `Game/ModelInfo/AtomicModelInfo.cpp` (#89) match. 11 come from that file: everything but two of
`CAtomicModelInfo`, `CDamageAtomicModelInfo` and `CTimeInfo::FindOtherTimeModel`. The other 10 are inlines that come out of
`BaseModelInfo.cpp`, as the unit in `config/functions.csv` is only a guess from their place in the executable. `SetAtomic` is a
draft, one byte short. `CCamera::LODDistMultiplier` is at 0xf0 here.

**Learned.** `FindOtherTimeModel` uses `strncpy(..., 4)` where Android has `strcpy`, and its `pTimeInfo` has no initial value.

**Decided.** `SetupVehicleUpgradeFlags` wasn't tried: its prefix tables are built on the stack here, so its body is a job of its
own, and it stays in asm. The constructors, `D0` and `D2` destructors and the inline virtuals of `CAtomicModelInfo` and
`CDamageAtomicModelInfo` stay too, as nothing here uses them: they'd come from `ModelInfo.cpp`, where the classes are created.

**Next.** `SetupVehicleUpgradeFlags`, and those inlines with `ModelInfo.cpp`.
