# 2026-12-02: Linux port: the post effects and an underwater scene side by side, the CCTV lines a row low (lx43, #4735)

The task: #4735's item 8 (night and infrared vision, heat haze, speed blur and the rest of `CPostEffects::Render`) and
item 1's underwater scene. Each effect was framed in the port (GL and Vulkan) and in the Windows exe under wine, then
compared. Real D3D9 on the laptop came later (below).

**Why win1's forced effects didn't show.** I added a hook at the start of `CPostEffects::Render` with a print of the
flags. It showed that `m_bNightVision` was still set when `Render` ran, but `m_bInCutscene` was 1. Printing
CCutsceneMgr's state showed a cutscene running (load status 2, play status 0) from frame ~110 to the end. That is the
new game's intro cutscene. It starts after the hook has placed the scene (frame 103), and under the hook's fixed
camera it can't be skipped: `Update_overlay` calls `SkipCutscene` only when the camera is in flyby mode. Every earlier
scene was framed with it running behind. That included the intro's peds, Sweet, Smoke and Ryder (the "peds placed
before the density went to 0" in the old difference pictures), and the cutscene shadows and LOD settings. Both builds
had it alike, so the earlier comparisons hold. The hook now waits for the intro cutscene to be skipped and cleaned up,
places the scene 100 frames later (frame ~230), and clears the intro mission's help text and the zone name. Night
vision then shows.

**Hook mechanics.** In the Windows exe, a block or a static added at the top of `Render` renumbers its later statics'
mangled names (`?m_SavePhotoInGallery@?HK@...`), and `build.py --link7` then stops: "isn't in a data section". So the
forcing is written as expressions, with no block and no static. `srand(4464)` at the same place gives the heat haze
the same random sequence in both builds. The port's `rand` is MSVC's (`crt.c`).

**Results**: docs/linux-port.md, "Post effects and underwater". Everything matches under wine. The grain is noise,
8x8 2.5 apart, and GL against Vulkan is as far apart. grove-rain differs from run to run of the same build as much as
between the builds.

**The fix: the CCTV lines** (`baim2dgl.cpp`, port code). They were a row low: 52.8 per pixel, PSNR 9.0 before, 0.9 /
36.2 after. RWMBR's half-pixel shift (#4744) put a quad's edges exactly on GL's pixel centres. In a flipped target GL
breaks those ties the other way from D3D9's top-left rule. The shift is now 0.5 - 1/128 pixel, so no edge lands on a
centre. shadow-noon (the #4744 case) and grove-hud are unchanged (8x8 0.9 and 0.7).

**Real D3D9.** Two runs on the laptop (`gta_sa.exe` on the GTX 1050) didn't reach the scene marker. The user was at the
laptop, so the scheduled task's window couldn't take the foreground, and the game's main loop spun in `PeekMessage`
without advancing. Both runs were stopped. The game's user folder (the user's own, from playing) was backed up, and the
coordinator restored it. Laptop runs wait until the laptop is free.
