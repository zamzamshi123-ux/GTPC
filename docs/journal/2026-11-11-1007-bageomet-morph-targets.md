# bageomet's morph target functions

## Done

- `RpGeometryAddMorphTargets` (74c310) matches in `src/RenderWare/world/bageomet.c`, from Android's code with two
  changes the asm asked for: the morph target size is an `if`/`else` on `rpGEOMETRYNATIVE` (Android starts from
  `sizeof(RpMorphTarget)` and adds), and each new target's `parentGeom` is stored after its bounding sphere.
- `RpGeometryRemoveMorphTarget` (74c4e0) is a draft: only the registers of its `RwFree` differ.

## Learned

- Starting `mtsize` from the constant and adding in an `if` gave other registers for `mtsize` and the total, and a
  different branch layout; the `if`/`else` with the whole sum in each arm gave the original's.

## Next

- `RpGeometryUnlock` (74c800) has the same texture, raster and pipeline counting as baworld's `RpWorldUnlock` draft;
  `RpGeometryCreate`, `RpGeometryStreamWrite` and `RpGeometryStreamRead` are untried.
