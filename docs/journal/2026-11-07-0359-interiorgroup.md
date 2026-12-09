# 2026-11-07: InteriorGroup_c from source

**Done:** 26 of the 28 functions left in #191 match. `SetupPaths` and `ContainsInteriorType` are drafts. `sub_596930` in the issue's
list is `Interior_c::Kitchen_FurnishEdges`, which was already matched in `InteriorKitchen.cpp`.

**Learned:** this binary differs from Android in small ways: `ReferenceAnims`, `DereferenceAnims` and `UpdatePeds` are `if` chains and
not `switch`es, the bounding box in `ArePathsLoaded` is plain `if`s, and `SetupShopPeds` adds its 1 to the count and counts with `<`.
`Interior.h` had its own `CNodeAddress`, and now uses `pathfind.h`, which needed a constructor for the class to be returned in memory.

**Decided:** `CPedModelInfo` is declared in `InteriorGroup.cpp` with only the member it uses, as `PopCycle.cpp` does, since #94 brings
the real class and the build broke when taking that header early (`Game.cpp` has its own `CPedType`). `CTaskInteriorBeInShop` derives
from `CTaskComplex` with padding to its 0x34 bytes until `TaskGoTo.h` exists.

**Next:** `SetupPaths` is down to `this` in `esi` against `ebx` and `node - 1` in `ebx` against `ebp`, with its stack slots following.
