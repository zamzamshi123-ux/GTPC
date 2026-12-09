# 2026-11-09: The CPool<ColDef> copies ColStore.cpp emits (#5)

**Done:** two template copies ColStore.cpp already emits from `Pool.h`, with no new source. `CPool<ColDef>::Delete`
(`sub_4110A0`) matches. The constructor (410f80, `CPool_CCollisionFile__constructor`) is equivalent: the crack moved it,
and the only difference is the base and index of the flag read in its loop (`[ecx + eax]` against cl's `[eax + ecx]`).

**Learned:** what held the constructor back before (docs/symptoms/2026-11-09-1451-equivalent-pool-ctor-rewrites-new-alias.md)
was that ColStore.cpp didn't include `<new>`. Without a visible `operator new[]`, cl 13.00 calls an array `new` through
`??2@YAPAXI@Z`, the same name as `Initialise`'s `new CQuadTreeNode`, so the one alias row couldn't reach both `_Znaj`
and `_Znwj`. With `#include <new>`, as stuntjump.cpp has, the pool's array `new`s decorate as `??_U@YAPAXI@Z`, which gets
its own `_Znaj` row, and `??2` stays `_Znwj` (docs/symptoms/2026-11-09-1527-array-new-needs-new-header.md).

**Left:** `GetSlot` (`CollisionFilePool__atIndex`, 410800) isn't ColStore.cpp's emitted copy: the original loads
`ms_pColPool` itself and is 0x20 bytes against 0x1c. `sub_410FE0`, `New` (411030), `sub_4110E0` and
`freeCollisionFilePool` aren't emitted by the file, and the rest of #5 is as before.
