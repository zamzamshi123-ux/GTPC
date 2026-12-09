# 2026-12-04: the heat haze and the underwater ripple scale to the resolution (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "the heat haze effect now rescales correctly when changing the resolution in-game" and "the
underwater ripple effect is now consistent across all resolutions" (SilentPatch for GTA SA, MIT, by Silent, used with
his permission), rewritten as plain source under `GTA_FIXES` in `CSettings__SetCurrentVideoMode` (osw.cpp, and the Linux
port's copy in osw_linux.cpp) and `CPostEffects::Render` (PostEffects.cpp).

**Causes, in our source.**

- Heat haze: `CPostEffects::HeatHazeFXInit` sizes the haze's scan and render squares by the HUD scale
  (`SCALE_HUD_X(47.0f)` and so on), and returns at once while `m_HeatHazeFXType` is `m_HeatHazeFXTypeLast`, the type it
  last set up. A change of resolution in the menu goes through `CSettings__SetCurrentVideoMode`, which calls
  `SetupBackBufferVertex` (and through it `HeatHazeFXInit`) before it puts the new screen size in `RsGlobal`, and the
  type hasn't changed, so the haze kept the squares of the resolution the game started in.

- Ripple: `CPostEffects::Render` calls `UnderWaterRipple` with `m_waterFreq` (0.04), and its sine runs over the screen's
  rows in pixels (`y * freq`, y stepping by the HUD-scaled `m_yoffset`), so the higher the resolution the more waves fit
  on the screen: at 1080 rows 2.25 times as many, finer ones as at 480.

**The changes.** Under `#if defined(GTA_FIXES)`: `CSettings__SetCurrentVideoMode` puts the new size in `RsGlobal` first,
then forgets the haze's type (`m_HeatHazeFXTypeLast = -1`) and sets the post effects up, so `HeatHazeFXInit` sizes the
haze for the new resolution (SilentPatch does the same around the four calls of it); the Linux port's copy of the
function gets the same lines. The ripple's frequency is divided by the screen's height over 480 (`SCREEN_HEIGHT /
DEFAULT_SCREEN_HEIGHT`), as SilentPatch does, so at 640 x 480 nothing changes.

**Next.** The other resolution scaling groups of #5007's Visuals list.
