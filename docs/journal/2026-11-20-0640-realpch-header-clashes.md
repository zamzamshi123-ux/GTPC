# 2026-11-20: realpch, the header clashes a real precompiled header shows

**Done:** the third step towards the original's real precompiled header. A full build with the 19 headers the
original's `.bss` order points to precompiled (docs/decompiling.md#a-real-precompiled-header) fails to compile in two
files only, and both are fixed here with no byte change:
- UserTracks.cpp: FileMgr.h's `#undef GetCurrentDirectory` has run before the file's own windows.h, whose macro then
  turns `CFileMgr::GetCurrentDirectory()` into `GetCurrentDirectoryA`. The file now `#undef`s the macro after windows.h,
  as FileMgr.h does; it calls the Win32 functions by their A names already (`lstrlenA`, `lstrcpyA`).
- TexturePool.cpp: rwcore.h declares `_RwD3DDevice` only if d3d9.h came before it, which a precompiled rwcore.h hasn't
  seen. The file now declares it itself, as RenderWare's D3D9 driver does (d3d9rendst.h).

**Learned:** Pools.cpp's `CPools::GetObject` turning into `GetObjectA` needs GenericGameStorage.h (which includes
windows.h) in the precompiled header. That header isn't among the 19, and windows.h precompiled breaks far more than
Pools.cpp: with pchbss's widest list (GenericGameStorage.h in it), most units stop at MemoryMgr.h's and MemoryHeap.h's
`memmove` member (C2059). So the original's precompiled header didn't hold windows.h, and GenericGameStorage.h stays as
it is.

**Next:** choosing the header list, with data-map.py, bss-order.py and data-coverage.py under `GTASA_PCH_FILE`.
