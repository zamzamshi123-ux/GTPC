# 2026-12-01: Linux port: the side-by-side scenes on real Windows, GTX 1050 and HD 630 (win1, #4735)

**Done:** docs/linux-port.md "Real Windows results" has the details.

- The 16 fixed scenes ran on the user's Windows 11 laptop with the hooked non-matching exe on real D3D9, once on the
  GTX 1050 and once on the HD 630. Against the port's frames the 8x8-block difference is 0.2-1.4 in every scene (the
  menu's 2.1 is its Spanish text), closer than wine was (1.2-3.1 in lx31/lxa's tables). The two GPUs agree with each
  other to 0.1-0.6. Fog (with the moving fog off) and texture filtering match; lx36's grainier ground under wine
  doesn't show on either GPU.
- The GPU was chosen per run without any system setting. The exe named `gta_sa.exe` gets NVIDIA's driver profile and
  draws on the GTX 1050; under any other name it draws on the Intel, which drives the display. D3D9 lists only one
  adapter.
- PC's full-screen exclusive mode changes the display to 800x600 at 120 Hz. Alt+Tab minimises the game and gives the
  desktop back its 1920x1080. Restoring the window brings the mode back, and the game draws on.
- Saves: the port's save loads in the Windows exe on the laptop, and the laptop's save loads in the port. Both report
  the same position, clock and money.
- The clang exe (D3D9/OpenGL/Vulkan) was tried on both GPUs: D3D9 and Vulkan play on NVIDIA; OpenGL hangs loading a
  game on NVIDIA; Vulkan doesn't reach the menu on Intel; RWMBR's full screen doesn't change the mode and draws the
  800x600 frame into a corner of 1920x1080.
- `scene-hook.patch` gained the switches the unattended Windows runs needed: `GTASA_SCENE_NODIALOG`, leaving the menu
  under `GTASA_SCENE`, `GTASA_SCENE_SHOT`, `GTASA_SCENE_BRIGHTNESS`, `GTASA_SCENE_NOINTRO`, `GTASA_SCENE_RENDERER`,
  `GTASA_NO_MOVINGFOG` (lx33's toggle, now in the patch) and `GTASA_SCENE_FX`.

**Not done / open:** DirectSound's levels (#4651's measurement: needs a loopback recorder on the laptop, ffmpeg not
approved yet). The gamma ramp can't be read back: GDI's ramp stays identity while D3D9's is set, so it must be
judged by eye. Night vision, infrared, heat haze and speed blur forced from `CGame::Process` are reset before
`Render`, so only the colour and darkness filters were compared. No underwater scene was run.

**Harness notes:** one D3D9 run stalled after "applied", the original's loading stall. The OpenGL hang left a
spinning game on the user's screen for 4 minutes before the harness killed it. Runs now give up 90 s after the
expected marker and aren't retried. The laptop was left as it was found apart from C:\gtasa-test. The game's user
folder and registry key, which the runs created, are exported there and removed.
