# 2026-11-09: ProcObjects.cpp's AddObject and AddObjects (#207)

**Done:** `ProcSurfaceInfo_c::AddObject` (5a32d0) and `AddObjects` (5a3850) match, from Android's source with three PC
differences the asm shows: AddObject has no debug log call when it runs out of matrices, its scaling block computes the
z offset after `Scale` rather than before, and AddObjects passes the triangle's `m_nLighting` to AddObject where Android
passes 0. `ProcObjects.cpp` now takes `CPlantLocTri` from `PC_PlantsMgr.h` instead of its own partial copy, and defines
`CBaseModelInfo::GetBoundingBox` inline as other files do, as the original reads the col model's box directly.

**Left:** sub_5A3260, which nothing ties to a class.
