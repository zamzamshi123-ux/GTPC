# 2026-11-07: PedAttractor.cpp's attractors, manager registration and vectors (#235, part)

**Done:** took 0x5edcf0 to the end of `Game/Peds/PedAttractor.cpp` (the rest of #235, 0x5e9680 to 0x5edcf0, stays free).
68 functions match: `CPedAttractor`'s constructor, `SetTaskForPed`, `RegisterPed`, `BroadcastArrival` (`sub_5eef80`) and
`BroadcastDeparture`; the ten subclasses' constructors, `GetType`s, deleting and base destructors and
`CPedPizzaAttractor::GetHeadOfQueueWaitTime`, with their vtables; `CPedShelterAttractor::GetDisplacement`,
`ComputeAttractPos` and `BroadcastDeparture`; `CPedAttractorManager`'s constructor, `RegisterPed`,
`RegisterPedWithAttractor` and both `BroadcastArrival`s (the private one is `sub_5ef920`); `GetPedAttractorManager`; and
13 `std::vector` instantiations (three default constructors, five `insert`s, five `push_back`s). `RestoreStuffFromMem`
(`sub_5EF710`) is a draft.

**Learned:** the attractors' arrays are VC7's own `std::vector`, and `<vector>` from `deps/vc7` gives their code byte for
byte (symptoms). A `while` search loop keeps the `push_back` after it a call where a `for` loop lets it inline. The PC code
uses iterator loops and `erase` where Android's `SArray` has index loops and `Remove`, and differs from Android in small
ways: `SetTaskForPed` pushes the pair's `m_pTask`, the manager's private `BroadcastArrival` returns the attractor's result,
and the public one tests `IsPedRegisteredWithEffect` as a bool.

**Decided:** `CPedTaskPair` stays in `PedGroup.h` (Android has it in `PedAttractor.h`) with Android's constructors added, and
`PedAttractor.h` includes `PedGroup.h`: moving it would have pulled `<vector>` and `Entity.h` into 18 files. `2DEffect.h`'s
`#define QT_TRIGGER_SCRIPT 5` became Android's `ePedQueueType`. `ms_tasks` and `ms_displacements` stay declared only, as
vectors have destructors (PR #548), which leaves the `const CTask *` and `CVector` vector constructors (`5edd10`, `5edd20`)
in asm: nothing else in the file uses them.

**Next:** `RestoreStuffFromMem`: find what keeps the original from folding `GetSlot`'s NULL into the flag test. The free
part of the chunk is mostly more vector and STL helper copies (`_Insert_n`, `_Ufill`, `erase`, destructors), which should
come out of the same `<vector>`, and the rest of `CPedAttractor` and the manager.
