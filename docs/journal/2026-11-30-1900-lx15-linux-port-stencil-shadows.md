# 2026-11-30: Linux port: PC's stencil shadows, StencilShadows.cpp as it is on RWMBR's stencil states (lx15, #4451)

**Done:**

- `src/Game/Renderer/StencilShadows.cpp` is compiled as it is in the port and leaves `platform-units.cmake`: its D3D9
  is RenderWare's stencil render states, Im3D, Im2D and one `RwD3D9SetStencilClear` call, so PC's code runs
  unchanged on a driver that gives those states GL's meaning. Two guards in the file, with both exes, the normal
  sha256 and the other gates unchanged: its d3d8.h GUID block is left out under `PLATFORM_LINUX` (as Building.cpp's),
  and under `GTA_PORT` with gcc or clang the port takes the address of the inline `AreStencilShadowsEnabled`, so the
  compiler emits the out-of-line copy Shadows.cpp and specialfx.cpp call (cl's 70f9b0). `render_null.cpp`'s six
  stand-ins are gone; `RwD3D9SetStencilClear` is RWMBR's `RwOpenGLSetStencilClear` with GL ES 2 and nothing with the
  null device.
- RWMBR's `barstate.cpp` kept the stencil states in its `RenderState` but sent none of them to GL and refused to set
  them (Android's game draws no stencil). Now (`PC:`) `rwRENDERSTATESTENCILENABLE`, `...FAIL`, `...ZFAIL`, `...PASS`,
  `...FUNCTION`, `...FUNCTIONREF`, `...FUNCTIONMASK` and `...FUNCTIONWRITEMASK` are set and read back, and go to GL
  through `renderer/glue/rwmbr_stencil.cpp` (`PC D3D9:`): RenderWare's `RwStencilFunction` is D3DCMPFUNC's and GL's
  order, its `RwStencilOperation` is D3DSTENCILOP's (D3D9's INCR/DECR wrap: `GL_INCR_WRAP`/`GL_DECR_WRAP`; the SAT
  ones clamp: `GL_INCR`/`GL_DECR`). The masks start at D3D9's (and GL's) all ones, where Android's were 1.
- The render queue's command table is Android's fixed one and rq/ was being changed for #4601, so the stencil calls go
  through `rqDebugMarker`'s slot, which no port code queues: the glue puts its handler there and queues four words.
  #4633 is to give the queue its own commands.
- PC's camera clear clears the stencil whenever it clears the depth (`_rwD3D9CameraClear`'s back buffer path with a
  stencil buffer); RWMBR's only on `rwCAMERACLEARSTENCIL`. `baintogl.cpp` now does as PC (`PC:`).

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`: `AreStencilShadowsEnabled` is true
(effects quality medium, a 32-bit back buffer with 8 stencil bits), `CStencilShadows__Process` builds 16-26 volumes
within 50 units (objects with shadow meshes; in play the bike and cars), and the two volume passes and the darkening
rectangle run every frame. With a debug switch (not committed) that draws the darkening rectangle opaque black, the
parked BMX in the alley behind Grove Street (frames 2800-3200, after the intro) has its shadow on the ground beside it,
wheels and frame in outline, where PC's z-fail count leaves the stencil at 1; without the switch it is PC's
translucent darkening (alpha 50 times the timecycle's shadow strength over 256, about 21 at 07:30): against a run
with the stencil test failed (the same switch), the ground in that outline is 7-9% darker in four frames (54.0 vs
58.5 ... 57.5 vs 63.1 mean level) and the lit ground beside it within 1%. The intro cutscene's cars and peds are
cutscene objects, not in the vehicle pool, so they cast none, as on PC. A run reaches play at about frame 2600 now
(#4601's crash was at the exit). The other volumes in these frames (objects with shadow meshes, 16-26 of them) leave
no counted pixel in view in these frames (not looked into further). Not checked against the
Windows exe side by side.
The texture colours in these frames are right (the HUD, CJ, the cars, the sky), so #4579 isn't needed for this and
stays open. Nothing in `src/` changed beyond the two guards; matching gates: see the PR.

**Not stencil:** peds have no stencil shadows on PC (`CStencilShadowObject` is for buildings and vehicles only); CJ's
and the peds' shadows are `CRealTimeShadow`'s, rendered to a texture, which this doesn't touch; in these frames CJ has
none (#4636).

**Left:** #4633 (the queue's own stencil commands); #4636 (the real-time shadows); a side-by-side with the Windows
exe of a car's and an object's shadow (wine); the rest of #4451's units (d3d9raster, d3d9texdic, TexturePool, RwCam,
Main.cpp) still open.
