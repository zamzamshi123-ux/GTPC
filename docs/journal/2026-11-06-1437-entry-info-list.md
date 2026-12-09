# 2026-11-06: CEntryInfoList::Flush and CompressTranslationVector (#151)

**Done:** `CEntryInfoList::Flush` (536e10) from Android's source, with `CEntryInfoNode::Remove` and `CPool::Delete` inlined
as they are here, and `dummy_536E90` as `CompressTranslationVector`, as its only caller is `CAutomobile::UpdateMovingCollision`
at the three places Android's calls it. Added `src/Game/Templates/Pool.h` (the part of Android's `CPool` used so far),
`src/Game/Core/Pools.h`, `EntryInfoList.h`, `EntryInfoNode.h` and `src/Game/Collision/CompressedFloat.h`. Renamed the asm
label `_EntryInfoNodePool` to `_ZN6CPools21ms_pEntryInfoNodePoolE`.

**Learned:** a global under a label that's neither Android's nor a placeholder fails the name check, and renaming the
label in `asm/` fixes it. Collision vectors are compressed shorts here, not Android's `CVector`s.

**Decided:** the seven stubs from 536ee0 to 536f50 stay in asm. Nothing refers to them, in code or data, Android's
`EntryInfoList.cpp` has nothing after `Flush`, and they're `thiscall` setters, so there's no class to put them in.
`CEntryInfoNode::operator new` and `delete` are written as Android has them, in this file, but not accepted: they're
`EntryInfoNodePool__allocate` (536dc0) and `__release` (536dd0), which `config/functions.csv` gives to `Entity.cpp`'s chunk.
`CompressTranslationVector` stays in this unit, though it probably belongs to `FileLoader.cpp`, whose functions follow.

**Next:** 536dc0 and 536dd0 already compare as `matches` from this file (not accepted), so whoever takes `Entity.cpp` can move them here and accept them.
