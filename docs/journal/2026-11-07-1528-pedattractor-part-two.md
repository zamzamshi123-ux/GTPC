# 2026-11-07: PedAttractor.cpp's remaining functions and std::vector copies (#235, part 2)

**Done:** took 0x5e9680 to 0x5edcf0 of `Game/Peds/PedAttractor.cpp`, building on #976 (part 1). 296 of its 309 functions
match, plus `5edd10` and `5edd20` from part 1's range (the `const CTask *` and `CVector` vector constructors), now that
`ms_tasks` and `ms_displacements` are defined. Game code: `CPedShelterAttractor::IsAtHeadOfQueue` and
`ComputeAttractHeading`, `CPedAttractor`'s `ComputeAttractPos`, `ComputeAttractHeading`, `AbortPedTasks`,
`IsRegisteredWithPed`, `IsAtHeadOfQueue`, `GetQueueSlot`, `Get{Head,Tail}OfQueue`, `GetTaskForPed`, `DeRegisterPed` and its
destructors; the manager's `RemoveEffect`, `HasEmptySlot`, `HasQueueTailArrivedAtSlot`, `IsPedRegistered*`,
`FindAssociatedAttractor`, `GetPedUsingEffect`, `GetRelevantAttractor`, `DeRegisterPed` and `BroadcastDeparture` (both
forms of each), the four `ComputeEffect*` copies, `CPedAttractorPedPlacer::PlacePedAtEffect`, the pool's `New`/`Delete`
and `operator new`/`delete` copies. The rest are out-of-line copies of `std::vector`, allocator, iterator and algorithm
inlines for the five element types. `CPedAttractorManager::IsApproachable` is a draft, 2 bytes off.

**Learned:** byte-identical copies of the pointer instantiations can only be told apart by who calls them and by order
(symptoms). The callers named most; the rest were lined up against our object's order, checked against the header's type
order where a family pins it, and left in asm where neither decides. The PC source differs from Android's in small ways:
operands of `IsRegisteredWithPed`'s compares the other way round, `RemoveEffect` returns its helper's result,
`IsApproachable` reads `ms_fInfluenceCosTheta` (the 0.25 after `ms_fInfluenceDistance`) and uses a plane form (`-d`),
and some branches the other way round (`HasEmptySlot`, `PlacePedAtEffect`).

**Decided:** `CPedTaskPair::Flush`, `ComputeDeltaPos` and `ComputeDeltaHeading` are inline in this file: their copies are
at the end of Ped.cpp's range (`5e95b0`, `5e9600`, `5e9640`, with `GetEffect`/`GetEntity` at `5e9570`/`5e9580`), filed
under #23, which is claimed, so they're left there and `GetEntity` isn't placed at `5e98a0`.

**Next:** `IsApproachable`'s last `n.z * w.z`; the `functions.csv` row for `5eccb0` spans `_Xlen<CPedAttractor *>`
(`5eccb0`, 0x80) and `_Buy<CPed *>` (`5ecd30`, 0x60) and wants splitting; the `ret`/`ret 8` and `_Tidy`-shaped copies
left (`5ea080`, `5eadd0`, `5eb380`, `5eb450`, `5eb810`, `5eb9c0`, `5ec3b0`, `5ec3e0`, `5ec820`) need their type told
apart; `5e9d70` (the pool's `GetSlot`) comes with `RestoreStuffFromMem`.
