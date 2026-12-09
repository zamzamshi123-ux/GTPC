# 2026-12-04: the weapon icon stays drawn after a crosshair with the near clip past 1 (GTA_FIXES, from SilentPatch, sp4, #5007)

**Done.** SilentPatch's "crosshair doesn't mess up the weapon icon when on a jetpack anymore" (SilentPatch for GTA SA,
MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CHud::DrawCrossHairs`
(hud.cpp): the three depth-write sets SilentPatch takes out (the original's 58e210, 58eab7 and 58eae1) aren't made.

**Cause, in our source.** `Render2dStuff` draws the HUD with the depth test and writes off. `DrawCrossHairs` turned the
writes off at its start and back on at its end, so everything `CHud::Draw` draws after a crosshair (the weapon icon
first) had them on. With writes on and the test off, RenderWare's D3D9 driver (`rwD3D9RenderStateZWriteEnable`,
d3d9rendst.c) turns the depth buffer on with the compare ALWAYS. `CHud::DrawWeaponIcon` draws the icon with
`CSprite::RenderOneXLUSprite` at ScreenZ 1, the depth of a point 1 unit away, which is below 0 once the camera's near
clip is past 1 (`CCamera::ImproveNearClip`: 2 on the jet pack, up to 5 in an aircraft; #4940's notes), and with the
depth buffer on the icon is clipped. So the icon vanished while a crosshair was drawn there.

**How it relates to #4940.** That was the Linux port's own clip of the same sprite: RWMBR's GL clipped it at the near
plane whatever the depth states, and its Im2D now holds screen z to 0..1. This one is the game's state leak, which
PC's D3D9 shows; the port, already holding z, drew the icon either way.

**Checked** with the scene hook under wine (wined3d), grove-hud with a probe giving CJ an M4, the script's crosshair
on every frame and the icon's near clip forced to 2: the probe read the depth writes on at the icon in the PC build
and off with `--fixes`; the PC build's frame has no icon, the `--fixes` build's has it.

**Next.** #5007's visual items.
