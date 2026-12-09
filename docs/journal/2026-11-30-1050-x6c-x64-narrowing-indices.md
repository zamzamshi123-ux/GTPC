# 2026-11-30: x64 class C, pointer differences and heap sizes kept in 32 bits (#4471)

**Done:** the game's 64-to-32 bit narrowings that come from a pointer difference or a heap block's size (`modern.py
--x64`'s `-Wshorten-64-to-32`, 214 places on main -> 110):

- **Indices from pointer differences**, written out with an explicit `(int32)`/`(Int32)` cast: anim block and
  animation indices (AnimManager, AnimBlendAssociation, PlayerPed, Ped, TaskAttack, TaskSecondary, TaskPlayer),
  streaming's model indices and its linked list's, CPool's slot indices (Pool.h), IPL entity counts, pickups, fires,
  the renderer's entity list count, the JPEG writer's sizes. All bounded by an array's size.
- **CMemoryHeap's block sizes** (`size_t` in HeapBlockDesc): explicit casts in MemoryHeap.cpp, MemoryHeap.h's
  `GetLargestFreeBlock` and MemoryMgr.cpp's `GetMemorySize`/`GetBlockSize`. The heap is far below 2 GB.
- **FxMemoryPool_c::GetMem** takes `s_native` (Int32 to cl 13, the type it had): the 32 effects' `operator new`s pass a
  `size_t`, which no longer narrows at each of them.
- **Real truncations fixed:**
  - Game.cpp's `MoveColModelMemory` relocated a moved collision block by an `int32` offset between two heap addresses,
    as MoveGeometryMemory did (#4439). It is now `s_native`.
  - `CShadows::StoreCarLightShadow`'s id is `s_native`: the vehicle passes `(uintptr_t)this + 22`, and it goes on to
    StoreStaticShadow's `u_native` id (#4429).
  - The frame hierarchy id (`s_native` since #4439) is kept whole in FillFrameArrayCB and FillFrameArrayCBnonskin; the
    stored upgrade parent id and the converted anim file index are cast.
- `CClumpModelInfo::GetAnimFileIndex` has its cast only under `GTA_PORT` (#4439 found that a cast added to that inline
  moves the count-fragile functions).

**Learned:** explicit casts to the type the value already had leave cl 13's and VC6's output alone, in `.cpp` files and
in Pool.h's and MemoryHeap.h's inlines too: both exes are byte-identical and count-windows.py's windows are unchanged
or wider (Stats 55a780 -0..+2, csv -0..+1). The ClumpModelInfo.h case (#4439) was a virtual inline; it stays behind
`GTA_PORT` rather than be tried again.

**Next:** string lengths and container sizes; the platform layer (osw.cpp, audio, timer, network); RenderWare.
