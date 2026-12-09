# 2026-12-04: a mirror whose camera update fails gives the camera back (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed an occasional crash when minimizing the game while standing next to a mirror" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CMirrors::BeforeMainRender`
(specialfx.cpp).

**Cause, in our source.** With a mirror in view, `BeforeMainRender` keeps the scene camera's rasters, puts the mirror's
(`pBuffer`, `pZBuffer`) on it, moves the camera to the mirror's side (`SetCameraUpForMirror`), clears, and then
`if (!RsCameraBeginUpdate(Scene.camera)) return;`. The update fails when the device is lost (the game minimised; also
a mirror raster that couldn't be made), and that return leaves the mirror's rasters on the camera and the camera on the
mirror's side. The frame goes on drawing with them, and when the device comes back `D3DDeviceRestoreCallback` sets
`d3dRestored`, so `BeforeConstructRenderList` calls `CMirrors::Init`, which destroys `pBuffer` and `pZBuffer` while
`Scene.camera` still holds them. SilentPatch's patch at 7271cb sends the failed test to the original's own restore
code (at 727203: both rasters, then `RestoreCameraAfterMirror`).

**The change.** Under `#if defined(GTA_FIXES)`: on the failed update, the camera gets its rasters back and
`TheCamera.RestoreCameraAfterMirror()` puts it back, as after a mirror drawn; then it returns.

**Checked** headless under wine, with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`. Once the scene is ready (Grove Street, no mirror there) the
probe sets a wall mirror (`TypeOfMirror`, `CreateBuffer`), makes the next `psCameraBeginUpdate` return FALSE (a
scratch flag in osw.cpp, as when minimised), calls `BeforeMainRender`, and looks at the camera:

| exe | camera's raster | z raster | camera position |
| --- | --- | --- | --- |
| PC | the mirror's | the mirror's | 2967 units away (the mirror's matrix) |
| `--fixes` | its own | its own | unchanged |

The probe then put PC's camera back by hand. The game wasn't minimised.

**Next.** #5007's list.
