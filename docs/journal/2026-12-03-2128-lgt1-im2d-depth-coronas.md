# 2026-12-03: the Linux port's coronas hidden by the depth test: Im2D's screen z as D3D9's depth (#4931, lgt1)

**Done.** The user's report on the port (Vulkan, RX 5700 XT): at the parking booth near (1729, -1008), 02:00, the
bollard lights' glow was cut off by a straight line across the pavement or missing, depending on the camera's angle,
and street lamps' coronas vanished under an overpass. Reproduced with the scene hook and a camera sweep (a scratch
addition to the hook, not committed: the look point turned a step every N frames, a frame and every corona's state
per step), on the port before and after, and on the Windows build under wine (D3D9 by wined3d) at the same place.

**Learned.**
- The lights: `bollardlight` (dynamic.ide 1215) has one 2dfx light, a `coronastar` corona of size 0.75 at night with
  no obstacle check; `mlamppost` (1294) one of size 2, `lamppost2` (1290) two of size 4. The coronas' own logic
  (CRegisteredCorona::Update's faded intensity, the off-screen flag) said visible at every step in both builds: the
  difference was in the drawing.
- CCoronas::Render draws each corona with the depth test on, through CSprite at `ZBufferVal`, D3D9's depth of its
  distance; PC's RenderWare hands Im2D's screen z to D3D9 as the depth value. RWMBR's Im2D (`baim2dgl.cpp`) passed it
  as GL's clip z (-1..1), so it reached the depth buffer at (z + 1) / 2, as if about twice as far: the ground nearer
  than that hid the lower part of the glow along a horizontal screen line, and a corona inside its lamp head was gone.
  Android rewrote CSprite's depth (`GetZVal`) for GL; the port keeps PC's code and maps the range in the driver.
- RQMatrix's `Scale3D` multiplies from the left, `Translate3D` from the right (glScale does from the right): a
  first try that translated, then scaled, put every 2D pass at the near screen z outside the clip volume, and the
  post effects' colour filter went with it. The side by side with wine showed it.

**Decided.** Im2D's projection takes z to 2z - 1 (a millionth inside the range), in the port's renderer only: the
matching builds don't contain it.

**Next.** The user to check the bollards and the overpass lamps on the GPU.
