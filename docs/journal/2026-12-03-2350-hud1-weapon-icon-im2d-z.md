# 2026-12-03: the Linux port's HUD weapon icon gone on the jet pack: Im2D z below 0 (#4938, hud1)

**Done.** The user's report on the port: the weapon icon (top right) disappears when flying with the jet pack, and
"randomly" at other times. Read the code, reproduced headless with the scene hook (an M4 given in a scratch addition,
a camera looking down on Grove Street so the world fills the HUD's corner, and a probe forcing the near clip that
`CSprite` uses for the icon), and compared with the Windows build with the same hook under wine and on the laptop's
real D3D9 (HD 630).

**Learned.**
- PC has no jet pack case in the HUD. On the jet pack `CTaskSimpleJetPack` calls `RemoveWeaponWhenEnteringVehicle(1)`:
  the Uzi/Tec-9 (or the pistol, or the sawn-off's slot bug) for a drive-by, otherwise the held weapon stays current
  with its model taken off CJ's hand. `CHud::DrawWeaponIcon` draws that weapon's icon either way (the weapon's TXD
  stays loaded: `CWeapon::Initialise` holds a reference), the fist through `CSprite2d` when unarmed. The weapon fade
  states are `ZONE_FORCE_ON` from `CHud::Initialise` on, so no timer is involved and the frame rate doesn't matter.
  The probe's log showed the TXD and the icon texture found on every frame.
- The icon goes through `CSprite::RenderOneXLUSprite` at ScreenZ 1, so its screen z is D3D9's depth of a point 1 unit
  away: about 0.95 at a near clip of 0.05, 0 at 1, and below 0 beyond (-1 at 2). `CCamera::ImproveNearClip` sets
  the near clip to 2 for a flying ped (jet pack or parachute more than 10 m above the ground; `gFlyingPedNearClip`,
  capped at 0.3 times the camera's distance), up to 5 in a plane or helicopter. The depth test is off for the icon,
  so the depth value itself doesn't matter, but GL clips the quad at the near plane; D3D9 doesn't clip XYZRHW
  vertices. Forced to 2, the icon was gone in the port and drawn on real D3D9 and under wine; at 0.05 drawn by all.
- The fist icon, the radar and the text use CSprite2d's near screen z and were never affected.

**Decided.** Port renderer only: RWMBR's Im2D (`baim2dgl.cpp`'s vertex copy) holds a vertex's screen z to 0..1, as
D3D9's depth range. Not GTA_FIXES: PC draws the icon, the port's GL clip was the difference.

**Next.** The user to check the jet pack and an aircraft on their GPU.
