# 2026-12-04: wet roads reflect lights again (GTA_FIXES, from SilentPatch, sp4, #5007)

**Done.** SilentPatch's "wet road reflections render properly again" (SilentPatch for GTA SA, MIT, by Silent, used with
his permission; its "RefFix", which gives the original's call at 6fb9a6 a screen z of 1.0), rewritten as plain source
under `GTA_FIXES` in `CCoronas::RenderReflections` (Coronas.cpp).

**Cause, in our source.** `RenderReflections` passes `RwIm2DGetNearScreenZ()` as the ScreenZ (a distance from the
camera) of each reflection's `CSprite::RenderBufferedOneXLUSprite`. That is RenderWare's near screen z, 0 on D3D9
(`_rwDeviceGetHandle`'s device, d3d9device.c), and the sprite divides by ScreenZ to work out the vertices' screen z,
so they got minus infinity and the reflections weren't drawn. The Linux port's Im2D holds z to 0..1 since #4940, so it
may have drawn them even without this; the bug is the game's either way.

**The change.** Under `#if defined(GTA_FIXES)`: ScreenZ 1.0, the depth of a point 1 unit away (as the HUD's sprites
use; the depth test and writes are off for the reflections).

**Checked** with the scene hook under wine, Grove Street at 23:00 in RAINY_SF with `CWeather::WetRoads` forced to 1
and a probe working out each reflection sprite's screen z as `RenderBufferedOneXLUSprite` does: PC's build passed 0
and got -inf for every sprite; the `--fixes` build passed 1 and got 0.70-0.90. The reflections the probe logged in
that view were below the frame's edge, so the frames themselves don't show the difference.

**Next.** #5007's visual items.
