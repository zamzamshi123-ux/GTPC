# 2026-11-30: Linux port: CJ's real-time shadow, camera textures D3D9's way up (lx17, #4636)

**Root cause:** not a missing render target. RWMBR's camera textures (`rwRASTERTYPECAMERATEXTURE`: an
`RQRenderTarget`, a framebuffer with a texture) worked: the shadow camera's ped, its invert, blur and fade all ran,
and the projection drew 95-100 vertices a frame onto the ground. But GL's framebuffers start at the bottom row and
D3D9's at the top, and PC's game samples every camera texture with D3D9's texture coordinates. Android's Im2D already
draws into a camera texture upside down (`baim2dgl.cpp`), so the 2D passes (invert, blur, resample, gradient) keep
D3D9's rows; the 3D view didn't. So the ped's silhouette was stored feet down, and:

- `MakeGradientRaster`'s distance fade (128 on the top row to 64 on the bottom, multiplied in) dimmed the feet and
  kept the head, the wrong end;
- `CastShadowEntityXYZ`'s projection laid the silhouette on the ground head first from the feet, away from where it
  should fall, at about a tenth of the ground's brightness.

**Done:** `_rwOpenGLCameraBeginUpdate` (`PC:`, `baintogl.cpp`) turns the 3D view upside down when the camera's raster
is a camera texture, as Im2D does there, and sets the front faces' winding to clockwise for that update (back to
counter-clockwise at its end; RWMBR's queue had `rqSetWindingOrder` and nothing used it). Nothing in `src/`; the null
renderer is untouched.

**Audit of the other render targets and screen copies** (the maintainer's question, "does anything render upside
down"):

- `CMirrors`' buffer (specialfx.cpp: 1024x512 or 512x256, a 3D view of the mirrored scene): the same case as the
  shadow camera, so it takes the same turn now; no mirror was in view in the checked frames (not seen in a frame).
- `CPostEffects`' front buffer (a camera texture filled by `RwRasterRenderFast` from the camera raster: colour filter,
  grain, heat haze, night/infrared vision, water): `OpenGLLockAndCopyRasters` locks the camera raster, which reads
  GL's rows from the top (`_rwOpenGLRasterLock`, y from height-1 down), and uploads it as a texture top row first,
  D3D9's order: nothing flipped. The colour filter over these frames lines up with the scene (no ghosted sky at the
  bottom).
- Textures from TXDs and images are uploaded top row first: nothing flipped (the HUD, the radar's tiles, the sky).
- The stencil shadows' darkening rectangle (#4639) samples no texture; the screenshots and the swap's blit to the
  window keep GL's order: nothing flipped.

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, frames 2900-3100 (the alley behind
Grove Street, 07:20-07:40), with the effects quality forced to very high by a debug switch (not committed: without
a `gta_sa.set` the quality is the menu's default; on PC peds' real-time shadows need high for the player or very
high for every ped):

- before: a debug switch drawing the shadow raster in a corner (`CRealTimeShadow::Render`) showed CJ white on black,
  head at the top; drawn opaque, the projected silhouette lay head first from his feet; with the shadow drawn and not
  drawn on alternate frames the difference was a head-first silhouette pointing away from the feet;
- after: the raster has the feet at the top (the gradient's bright end), and the on/off difference is a silhouette
  starting at CJ's feet, legs first. The ground under it is about 10% darker (58.6 vs 65.2 mean level in a 60x30
  patch by the feet), which is PC's own strength: the timecycle's shadow strength (about 110 at 07:30) over 255, times
  the faded silhouette (0.5 at the feet, the gradient's 128).
- the branch with main merged in (#4639's stencil shadows, #4642's input) ran again in a `bwrap` sandbox with its own
  `/dev` and no `/run/udev` (lx18's recipe, so no real input device is opened): frames 2900-3100 draw as before,
  CJ's shadow at his feet and the parked BMX's stencil shadow beside it. The earlier runs were on main before #4642
  (no joystick code).
- Not checked side by side against the Windows exe (wine).
- The `-DGTASA_PORT_RENDERER=null` build doesn't compile RWMBR, so the change doesn't reach it; matching gates: see the PR.

**Left:** a mirror in a frame (an interior with one); the side-by-side with the Windows exe.
