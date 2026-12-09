# 2026-12-03: PC's Antialiasing on the port's GL ES 2 and Vulkan, plus 8x/16x and FXAA (aa1, #4941)

**Done**
- The user asked for "more levels of antialiasing: opengl/vulkan doesn't have any, we should have the original and
  maybe more antialiasing methods" (2026-12-04 local time).
- The original: `render_null.cpp`'s `RwD3D9EngineGetMaxMultiSamplingLevels` used to return 1, so Display Setup >
  Advanced > Antialiasing only showed "off". It and `RwD3D9EngineSetMultiSamplingLevels` / `RwD3D9ChangeMultiSamplingLevels`
  now follow `d3d9device.c`'s logic: a level is a sample count, and a level the device lacks steps down to one it has.
  They run on the counts the backend reports (`rwmbr_os.cpp`'s `PortRendererSetSampleCounts`), and the backend takes
  the chosen count at its next swap.
- GL ES 2 (`rwmbr_gl.cpp`): multisampled renderbuffers on RWMBR's back buffer framebuffer, with a single-sampled
  resolve that every reader goes through: the camera copies, `rqReadPixels`, the swap and its screenshots.
- Vulkan (`RQVKDevice.cpp`): a multisampled colour and depth, with the old colour image as their resolve
  (`vk::ResolveBack`, run lazily when something reads it). Pipelines take the sample count in their key and
  `rasterizationSamples`.
- Port-only additions: 8x and 16x after PC's levels in the selector (`GTA_PORT`), shown as "4" and "5"; FXAA in the
  swap's pass (`settings.ini` `FXAA=1`, `GTASA_PORT_FXAA`); `GTASA_PORT_MSAA` for tests. Documented in
  docs/linux-port.md#antialiasing.

**Frames** (car-close, 800x600, the port with scene-hook.patch; `side-by-side.py linux` with `GTASA_PORT_MSAA` /
`GTASA_PORT_FXAA`; Vulkan on lavapipe, GL on llvmpipe, Xvfb, two runs at a time):

| setting | Vulkan fps | GL ES fps | whole frame against off (mean RGB, PSNR) |
|---|---|---|---|
| off | 40.4 | 50.0 | - |
| 2x (steps down to off: lavapipe and llvmpipe have 1, 4, 8) | 38.3 | 49.9 | identical setting |
| 4x | 25.9 | 25.4 | means within 0.8, 33.5 / 30.7 dB (edges only) |
| 8x | 20.4 | 23.9 | means within 0.9, 32.4 / 31.2 dB |
| FXAA | 40.9 | 44.7 | means within 0.1, 30.4 / 30.5 dB |

- In the crops (car edges, wheels, roof line), 4x and 8x smooth the silhouettes on both backends, and FXAA softens the
  silhouettes a little less. Thin texture lines (the car's panel seams) stay dotted under every setting, as they do
  with MSAA on PC.
- Post effects at 4x against off: fx-heathaze (Vulkan, GL), fx-radiosity (Vulkan) and underwater (GL) all read the
  back buffer through its copies, and their whole frames agree (means within 0.6, 28-32 dB). Underwater differs only
  in its random birds. Cost there: heat haze on Vulkan 18.9 to 11.3 fps, on GL 32.3 to 13.3; underwater on GL 80.8 to
  31.1.
- PC's D3D9 under wine (wined3d on llvmpipe; lgt1-hook's hook exe, a gta_sa.set from the port's menu run with level 4):
  its frame is antialiased like the port's 4x. That set file also carried the port's resolution index, so wine drew
  at 640x480: its 23 fps can't be compared with the 37 fps it reached off at 800x600.
- The menu (driven through a test pad file to Display Setup > Advanced, Vulkan): the entry cycles OFF, 1, 2, 3, 4, then
  OFF again. Return on "3" (level 4) traced `antialiasing: 4 samples chosen` and then `back buffer 800x600, 4 samples`
  at the next swap, and saved level 4 in gta_sa.set.

**Learned**
- lavapipe and llvmpipe have 1, 4 and 8 samples, so PC's levels 2 and 3 ("1" and "2") step down to none there, as on
  any card without those counts. PC's level 3 (3 samples) never exists on GL or Vulkan; on PC it steps down to 2.
- The Windows clang exe compiles `render_null.cpp` without `<windows.h>`, and `modern.py --link` caught it
  (`LONG`/`DWORD`). With the fix it links with D3D9, OpenGL and Vulkan, and FXAA's module is in the SPIR-V table.

**Decided**
- The port's extra levels are shown as the next numbers rather than "8x": PC's menu shows bare numbers, and this needs
  no new text. FXAA stays out of the menu, since it would need text that PC's GXT doesn't have.
- FXAA runs at the swap, over the whole frame including the HUD, like a driver's FXAA. The back buffer and the post
  effects' copies stay as PC draws them.

**Next**
- Real GPUs: check the counts they report, and the cost per level on hardware.
