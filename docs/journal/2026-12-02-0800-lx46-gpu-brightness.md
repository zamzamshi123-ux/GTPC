# 2026-12-02: Linux port: the GPU's "2 levels brighter" frames were an unsettled colour filter (lx46, #4792)

The task: #4792. In rv14's matrix (#4732) the port's frames on the RX 5700 XT (radeonsi, RADV) were about 2 levels
brighter than the same build on llvmpipe/lavapipe, on GL ES 2 and Vulkan alike. Was it the GPU's rounding (blend,
dither, sRGB, the gamma ramp) or the port?

**Neither: it was the scene hook's timing.** The steps:

1. The same build on both drivers through SDL's offscreen driver (only `/dev/dri` differs) with a warm Mesa shader
   cache: the means agreed to 0.2. Not the GPU, so not blending, dithering or a surface format.
2. With a fresh shader cache, as the matrix runs: the first shot at "ready" was +1.9 red, +1.3 green, +0.2 blue, and
   a shot 1.5 s later was back to llvmpipe's. Something settles over real time.
3. With the colour filter off (`m_bColorEnable` cleared in a scratch copy of the hook), the GPU's shots were steady
   and 0.0-0.2 from llvmpipe's. So the shift is the colour filter's.
4. A trace of `CPostEffects::Render`'s `extraMultiplierLocal`: the intro leaves it at 0.27 (CJ's lighting there is
   0.22). The scene's noon lighting is 0.55, so it climbs to the cap, 0.35, at 0.0005 per time step: 3.2 s of game
   time. Until then the colour filter's extra multiplier is above 1 (1.06 at ready on the GPU) and the frame is
   brighter.

#4732 turned the frame limiter off from "applied" to measure frame rates. The hook's 200 settling frames were then
about 2 s of game time at the GPU's 110 fps, against about 6 s at llvmpipe's 30-35 fps. Before #4732 the limiter held every
run to at most `RsGlobal.maxFPS` (30), so win1's real D3D9 frames (#4762) and the earlier comparisons were taken settled.

**The fix** is in `scene-hook.patch`, a test tool, not port code. "ready" now waits for 200 frames and also
15 s of game time since "applied" (`$GTASA_SCENE_SETTLE_MS`). That covers the multiplier's whole range, 0.35 / 0.0005
time steps = 14 s. The frame rate is still measured over frames 100-200. The save waits for "ready" as before.

**Numbers** (grove-noon, i386 build, |A-B| of 8x8 means; mean B-A per channel):

| run | vs wine D3D9 (rv9's cl13) | vs win1's GTX 1050 | mean shift vs GTX 1050 |
|---|---|---|---|
| llvmpipe, old hook | 1.1 | 1.36 | +0.3 -0.8 -0.2 |
| radeonsi, old hook | 1.9 | 2.07 | +2.1 +1.7 +0.6 |
| llvmpipe, new hook | 1.1 | 1.27 | +0.3 -0.1 -0.2 |
| radeonsi, new hook | 1.3 | 1.17 | +0.2 -0.1 -0.1 |

More scenes (car-close, grove-evening, shadow-noon, Vulkan) are in docs/linux-port.md, the matrix's results.

**What is left** after the fix is smaller and depends on the scene. grove-noon and car-close agree between the GPU and
llvmpipe in their means. shadow-noon is +1.2 red on the GPU (+0.6 with the colour filter off), and grove-evening is
+0.5-0.7. GL ES 2 and Vulkan on the GPU give the same frame to 0.02, so it is in arithmetic both APIs share on the GPU.
The difference picture is noise on the textured ground with a slight lean. Ruled out, one switch at a time in a
scratch build:

- the anisotropy (RWMBR's default 2x, off): no change;
- the DXT decoder (the port's CPU decoder on both drivers): still +1.0 red. It does move both drivers by about 1 level
  against their own BC1 decode;
- radeonsi's 16-bit `mediump` (`AMD_DEBUG=nofp16`): no change, and Vulkan has no precision qualifiers anyway.

Real D3D9 on the GTX 1050 sides with llvmpipe in those two scenes. It is left on #4792 as a finding: at most about
1 level, and only in some scenes.
