# 2026-12-04: a photo or screenshot no longer leaks a screen-sized surface (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "fixed a memory leak when taking photos" (SilentPatch for GTA SA, MIT, by Silent, used with
his permission), rewritten as plain source under `GTA_FIXES` in `psGrabScreen` (osw.cpp).

**Cause, in our source.** `psGrabScreen` (the D3D9 builds' `RsGrabScreen`) makes a system-memory surface of the
display mode's size with `CreateOffscreenPlainSurface`, copies the front buffer into it, locks it and copies it into a
new `RwImage`, then returns the image with the surface still locked and never releases it. Its callers are the
camera's photo (`TakeJPegPhoto`, `JPegCompressScreen`, which destroys the image) and the screenshot (`RwGrabScreen`):
each photo left a surface behind, 1.9 MB at 800x600 and 8 MB at 1920x1080.

**The change.** Under `#if defined(GTA_FIXES)`: the surface is unlocked and released before both returns. The Linux
and macOS ports have their own `psGrabScreen` (the camera raster's pixels), which makes no surface; the clang Windows
exe's D3D9 renderer runs this one.

**Checked** headless under wine (D3D9 by wined3d), with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`: once the scene is ready the probe calls `RsGrabScreen` 20
times, destroying each image as the callers do, and sums the process's committed private memory (`VirtualQuery`)
before and after, twice.

| exe | 20 grabs of 800x600 | 20 more |
| --- | --- | --- |
| PC | 175.1 MB to 212.6 MB (+37.5 MB, 1.875 MB a grab: one 800x600x4 surface each) | 212.6 to 250.2 MB |
| `--fixes` | 175.6 MB to 175.6 MB | no change |

The photo itself (`CWeapon::TakePhotograph` to the gallery) wasn't taken in play; it goes through the same function.

**Next.** #5007's list.
