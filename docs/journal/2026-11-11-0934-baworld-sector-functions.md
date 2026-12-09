# baworld's sector functions, and two free-list setters

## Done

- Nine of baworld's functions that were still in asm (under `RenderWare/driver/d3d9` in functions.csv, #341) match in
  `src/RenderWare/world/baworld.c`: `_rpWorldSectorDeinstanceAll`, `_rpWorldSectorDestroyRecurse`,
  `_rpSectorDefaultRenderCallBack`, `_rpWorldForAllGlobalLights`, `_rpWorldFindBBox`,
  `_rpWorldSetupSectorBoundingBoxes`, `RpWorldSectorGetWorld`, `RpWorldRender` and `WorldSectorRender`. The SDK's
  baworld.obj names all of them.
- `_rpWorldSectorForAllLocalLights` and `RpWorldUnlock` are drafts, with what differs in their comments.
- `RpHAnimHierarchySetFreeListCreateParams` (7c45e0, in rphanim.c) and `RwStreamSetFreeListCreateParams` (7ec760, in
  bastream.c) match. rphanim.c said the game didn't have the first; it does, at 7c45e0.

## Learned

- PC's sectors have one atomic list (`collAtomicsInWorldSector`) where Android has two, and the deinstance and destroy
  functions test each subtree for NULL before recursing and destroy the sector's mesh too.
- PC's `RpWorldUnlock` inlines a mesh builder that also counts each triangle's distinct textures, rasters and
  pipelines for the 3.6 `_rpBuildMeshAddTriangle`. cl doesn't inline it, and with `__forceinline` it differs in
  register choice and when `ebp` is saved.
- `_rpSectorDefaultRenderCallBack`'s `ja` over a `return sector` came from `if (sector->numTriangles <= 0) return
  sector;` ahead of the body.
- Parentheses round a copied float's value give `fld`/`fstp` (symptom file of the same time).

## Next

- RpGeometryUnlock (74c800) has the same texture, raster and pipeline counting as RpWorldUnlock.
