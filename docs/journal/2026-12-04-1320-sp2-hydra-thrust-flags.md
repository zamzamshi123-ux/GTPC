# 2026-12-04: the Hydra's thrust matrices get clean RenderWare flags (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed Hydra's jet thrusters not displaying due to an uninitialized variable in RwMatrix"
(SilentPatch for GTA SA, MIT, by Silent, used with his permission; that fix by B1ack_Wh1te), rewritten as plain source
under `GTA_FIXES` in `CPlane::PreRender` (Planes.cpp).

**Cause, in our source.** With the Hydra's engine on, `PreRender` gives each of its four nozzle effects
`GetMatrix() * *(CMatrix *)pNozzleMat` through `FxSystem_c::SetMatrix((RwMatrix *)&nozzleMat)`. `CMatrix`'s
`operator*` (Matrix.cpp) starts from `CMatrix mat;`, which sets only the attachment, and fills the rotation and the
position: the word after the right vector, an `RwMatrix`'s `flags`, stays as the stack had it, and `SetMatrix` copies
it into the effect's parent matrix (`CopyParentMatrix` made it the effect's own). `RwMatrixMultiply` (bamatrix.c)
copies the other operand when one has `rwMATRIXINTERNALIDENTITY`, so with that bit in the garbage the effect's
`m_offsetMat * parent` was the offset alone, by the map's origin: no thrust on the plane.

**The change.** Under `#if defined(GTA_FIXES)`: each product's flags are set to 0 (`rwMatrixSetFlags`) before
`SetMatrix`, as SilentPatch does after each of the four calls.

**Checked** headless under wine, with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`: the scene's car is a Hydra with its engine held on, and
`PreRender` logs the first three products' flags word as `operator*` left it. Both builds: 3f800000, then 08f56b94
(08f5391c with the fixes): stack garbage, as read, but with the identity bit clear in these runs, so the missing
thrust itself wasn't seen. That the bit hides the thrust is read from `RwMatrixMultiply`, not watched.

**Next.** #5007's list.
