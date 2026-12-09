# 2026-12-04: shooting stars are drawn untextured, white (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed black shooting stars, they are now white as originally intended" (SilentPatch for GTA
SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CClouds::Render`
(clouds.cpp).

**Cause, in our source.** Before 5:00 in extra sunny weather, `CClouds::Render` draws a shooting star for 800 ms of
every 8.192 s: a two-vertex `RwIm3DTransform` line (`rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA`, white fading out) drawn as
a polyline. It sets the blend states before it but not the texture: whatever raster the sprites drawn before it left
(the rainbow's and the coronas' sprite buffer) stays on, and the line's vertices have no UVs, so it samples the
texture's corner and comes out black. The original's call is at 714610, where SilentPatch sets the texture raster to
NULL first.

**The change.** Under `#if defined(GTA_FIXES)`: `RwRenderStateSet(rwRENDERSTATETEXTURERASTER, NULL)` before the
transform.

**Checked** by reading only. A scratch probe (not committed) in the `build.py --nonmatching` exe under wine, logging the
texture raster just before the star's transform in a 3:00 Grove Street scene, logged nothing in either build: the star
branch wasn't reached in that scene, so nothing was seen.

**Next.** #5007's list.
