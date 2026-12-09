# 2026-12-01: Linux port: shadows in the wrong place, D3D9's pixel centres (lx36, #4744)

Reported from playing the port (RX 5700 XT, GL and Vulkan, windowed 2560x1440): "shadows are not placed exactly in
the right position".

**Which shadows:** CJ's real-time shadow (`CRealTimeShadow`, effects quality high for the player, very high for every
ped). The projected decals (`CShadows`' blobs, the car's `shad_car`, poles), the stencil volumes (#4639) and the
headlight shadows are placed by the game's own code in world space (`RwIm3D`) and come out where the Windows build has
them. The real-time shadow is the only one drawn through 2D passes over a texture.

**Measured** with `side-by-side.py` and the scene hook, three new scenes (`shadow-morning`, `shadow-noon`,
`shadow-evening`: CJ and a car in Grove Street, close, from above, 08:00, 12:00, 18:00, weather 0), the Windows build
under wine (wined3d's D3D9 on llvmpipe) as the reference. A scratch-only line in `RenderStoredShadows` drew each
real-time shadow's texture in the top left corner (`CRealTimeShadow::Render`, 64x64 over 160x120 pixels) in both
builds, and logged its bounding sphere: the same in both (radius 1.1417, centre 2475.335 -1668.068 13.186 at noon),
so the ped and the shadow camera were the same and only the texture differed. The texture's centroid, in texels:

| scene | Windows | port before | port after (GL) | port after (Vulkan) |
|---|---|---|---|---|
| shadow-noon | 30.19, 29.45 | 25.20, 24.51 | 30.20, 29.47 | 30.28, 29.48 |
| shadow-evening | 32.46, 29.60 | 27.40, 24.80 | 32.45, 29.59 | 32.46, 29.40 |
| shadow-morning | 30.09, 30.48 | 24.93, 25.49 | 30.08, 30.44 | 30.02, 30.44 |

Before: 5 texels off on each axis whatever the sun's direction, and sharp where Windows' is soft (the legs apart,
holes in the body); on Vulkan before, at noon, 25.23, 24.51, the same. The 64 texels cover 2.51 m in the shadow camera's view (1.1 times the sphere's radius each way),
3.9 cm a texel, so about 20 cm on each axis, 28 cm across; on screen at 800x600 CJ's shadow was 10-15 pixels off
(three times that at 2560x1440), and darker for being unblurred.

**Cause:** D3D9 puts a pixel's centre at whole screen coordinates, GL and Vulkan half way between them, and PC's
RenderWare passes Im2D's coordinates to D3D9 as they are (`_rwD3D9Im2DRenderPrimitive`). `CShadowCamera`'s 2D passes
are written for that: `RasterResample` gives its quad D3D9's half texel (`TEXELOFFSET`, 0.5; Android's is 0), and
`RasterBlur`'s two quads `(TEXELOFFSET + 0.5) / size` and `(TEXELOFFSET - 0.5) / size`, so on D3D9 every pass samples
between four texels, a 2x2 box. The port's Im2D (`baim2dgl.cpp`, Android's) mapped the coordinates to GL's pixel
edges, so each pass sampled half a texel further on: a texel centre, a plain copy one texel over, four blur passes
(`REALTIME_SHADOW_BLUR_PASSES`) and the resample's half, 4.5 texels, plus the shadow camera's own half pixel at 128.

A first try added the half pixel as a translation after the scale in `SetupScreenSpaceProjection` and changed nothing:
RWMBR's `emu_glScalef` multiplies the matrix on the left (`RQMatrix::Scale3D` scales rows), where its `emu_glTranslatef`
multiplies on the right, so that translation was in pixels divided by the width. It's in the pixel translation now.

**Fix** (port code only, `PC:`): Im2D's projection draws a vertex half a pixel right and down (`width * -0.5 + 0.5`,
`height * -0.5 + 0.5`), and `_rwOpenGLCameraBeginUpdate` moves the 3D view by the same half pixel in clip space
(`1 / width`, `-1 / height`, before the camera texture's turn of #4646), so everything is drawn where D3D9 draws it and
a camera texture holds what PC's held, where PC's had it. Both backends take it (the Vulkan one keeps GL's clip space,
`RQVK.h`). The rest of the frame moves by half a pixel, as D3D9's is.

**Verified:** the table above (after: within 0.1 texel of Windows, and as soft); the scenes' frames side by side
(Windows, before, after) in the scratchpad; the frame outside the shadow unchanged but for the half pixel.
Matching builds untouched (gates in the PR).

**Not changed:** the other shadows needed nothing; the ground's texture is grainier under wine than in the port
(filtering, not this issue).
