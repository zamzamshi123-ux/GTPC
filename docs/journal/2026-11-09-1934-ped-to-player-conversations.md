# 2026-11-09: CPedToPlayerConversations::Update (#33)

**Done:** `CPedToPlayerConversations::Update` (`43b0f0`, 4256 bytes) matches, from Android's source. The changes:

- the `P2PSTATE_` enum, at the top of `conversations.cpp` rather than in the class, because one more declaration in `conversations.h` flipped `cHandlingDataMgr::LoadHandlingData` after merging main;
- the real `IKChain.h` in place of the file's local `IKChainManager_c` stub;
- no gang wars test;
- `CPedType::IsFemaleType` for the female ped types;
- `bool` results tested without `== true`;
- `RandomSeed & 255` for Android's `(UInt8)` cast;
- the physique test's two halves the other way round;
- the compare orders in the two symptom files.

The branch also merges main, keeping main's fuller `CPed` fields at `0x755`–`0x784`.

**Learned:** Android's `(UInt8)pPed->RandomSeed` on a `uint16` gave `movzx`. The original's `xor eax, eax; mov al, [esi + 0x20]; and eax, 0xff` came from `pPed->RandomSeed & 255`.

**Next:** the rest of #33.
