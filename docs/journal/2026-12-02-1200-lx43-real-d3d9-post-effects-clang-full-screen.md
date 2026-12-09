# 2026-12-02: real D3D9 for the post effects and underwater; the clang exe's full screen, capture, mode changes and Alt+Tab on the laptop (lx43, #4735, #4766, #4780)

**The laptop runs.** The user plays on the laptop, so their user folder and `gta_sa.set` (1280x1024) are there. The
first runs read those settings, and the game stalled on the intro's NVIDIA logo. Its main thread was in
`CPad::UpdatePads` from `WinMain`, at 115 s of CPU, while a GDI probe showed the logo with the game in the foreground.
I made two changes to the hook:
- `$GTASA_SCENE_USERDIR`, in `InitUserDirectories`, gives each run a user folder of its own, so the user's settings
  and saves are neither read nor written;
- the runs also set `GTASA_SCENE_NOINTRO`.

The harness, a scratch copy of win1's `winrun.py`, now does three things around each run:
- before it, it records the user folder's and `HKCU\Software\Rockstar North Ltd`'s state and backs them up;
- after it, it checks that the folder is unchanged, and removes the key only if the run created it;
- it stops instead of running if any game process is already running.

All 30 runs left the folder unchanged, and the key stayed absent. The idle check (`GetLastInputInfo`) wasn't needed:
the game had the foreground at once.

**Real D3D9 frames**: docs/linux-port.md, "The same scenes on real D3D9". Every post effect and the underwater scene
match on both GPUs (8x8 0.4-1.5, and 2.6-2.9 with grain, where the two GPUs also differ by 2.4-2.6). grove-rain is
hazier on D3D9, and more so at a higher frame rate. It looks like the game's own frame-rate dependence (the rain's
particles) and isn't followed.

**The clang exe** (-O2, Vulkan, the hook): docs/linux-port.md, "Re-checked on the laptop". `$GTASA_SCENE_MODES`
(new in the hook) changes the resolution in play the way the menu's entry does. At each mode, GDI's capture equals the
game's frame through PC's gamma ramp (0.2-0.5), on both renderers and both GPUs. The trace has the expected window
lines and `VK_EXT_full_screen_exclusive enabled`. There is no lit rectangle after mode changes, and Alt+Tab works. A
first try had changes 300 frames apart, which was faster than the probe, so `GTASA_SCENE_MODE_FRAMES=1500` was used.

**Left for the user**: the plain clang exe (no hook) at -O2 from 35584d0b0, as `C:\gtasa-test\game-clang\gta_sa.exe`
and `C:\gtasa-test\game\gta_sa_clang_vk.exe`.
