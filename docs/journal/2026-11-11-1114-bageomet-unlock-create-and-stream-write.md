# bageomet's unlock, create and stream write, and the sunk pushes again

## Done

- Three drafts in `src/RenderWare/world/bageomet.c` (#338):
  - `RpGeometryUnlock` (74c800): PC's version, which counts the geometry's distinct textures, rasters and pipelines for
    `_rpBuildMeshAddTriangle` as `RpWorldUnlock` does, and calls `_rpMaterialListGetMaterial` with no test of
    `matIndex`. Registers and frame differ (442 bytes).
  - `RpGeometryCreate` (74ca90): Android's, with the flags computed from `format & rpGEOMETRYFLAGSMASK` first, the
    texture coordinate tests as `> 0` and `format` copied into a local (FAKEMATCH #563's copy, which puts the flags in its
    argument slot and gets the frame). What's left is `numVerts` kept in `edx` where the original reloads it, and the
    original's `cmp eax, 10000h / jge` straight to the RWERROR.
  - `RpGeometryStreamWrite` (74ced0): Android's. The original gives each failure its own epilogue returning the 0 in `eax`.
- `RpLightStreamWrite`, `RpLightGetConeAngle` and `_rpLightChunkInfoRead` (balight, #345) were looked at again and stay
  drafts: the first is the per-return epilogue family (so `ClumpLightStreamWrite` in baclump still can't be accepted), the
  second the `fld st(0)`/`fstp` inside the SDK's `RwIEEEACosfMacro`, the third the sunk `push esi`.

## Learned

- The SDK's `RWRETURN`, a `do`/`while (0)`, a `goto` to a shared return, and `while`, `for` or `switch` forms of the first
  test don't give the original's prologue with returns in place
  (docs/symptoms/2026-11-11-1114-the-sdks-idioms-dont-move-the-sunk-pushes.md). An empty `if` with the return in the
  `else` saves on entry but moves the return to the end, like the nesting.

## Left

- `RpGeometryStreamRead` (74d190) is free in #338, not started.
