# 2026-11-07: PC_PlantsMgr_overlay

**Done:** five of #229's seven functions, from Android's `Code/Pipes/PC_PlantsMgr_overlay.cpp`, in
`src/Game/Pipes/PC_PlantsMgr_overlay.cpp`, with partial `PC_PlantsMgr.h`, `PC_GrassRenderer.h`,
`VU/CustomGrassPipe/PlantSurfPropMgr.h` and `Core/SurfaceTable.h`: `CPlantSurfPropMgr::AllocSurfProperties`,
`LoadPlantsDat` and `Initialise`, `CGrassRenderer::Initialise` and `CPlantMgr::ReloadConfig`. `CPlantMgr::Initialise`
and `sub_5DDB60` are left in asm.

**Learned:**

- Android's `LoadPlantsDat` is empty. PC's reads `DATA\PLANTS.DAT`, as written here from the asm: a line per surface and
  plant, 18 fields split on spaces and tabs, the surface named through `g_surfaceInfos`, and it returns false (leaving the
  file open) on a short line, an unknown surface or a full table. Its error message ("... See Andrzej to fix this.")
  goes to a local buffer and nowhere else.
- PC's `CPlantSurfPropMgr::Initialise` returns what `LoadPlantsDat("PLANTS.DAT")` does, and `ReloadConfig` stops if it
  fails. The defaults set the wind bending before the density.
- The asm's `getSurfacePtr` (`6f9de0`) is `CPlantSurfPropMgr::GetSurfProperties`, so its label was renamed to Android's.
- `ReloadConfig` copies zero `CVector`s, which cl builds once on the stack, and sets the list links through the arrays
  (FAKEMATCH #636).
- `CPlantMgr::Initialise` calls the static `loadGrassModelSet` with registers, so it has to be compiled with it, in
  `PC_PlantsMgr.cpp` (#228) (`docs/symptoms/2026-11-07-0053-...`).

**Decided:** `sub_5DDB60` returns false and nothing calls it. Android has no function like it here, so it has no name and
is left alone.

**Next:** `CPlantMgr::Initialise` with #228's `loadGrassModelSet`.
