# 2026-12-03: the clang exe's GL and Vulkan against D3D9 on real Windows, with resolution changes in play (rv17, #4689)

**What was run.** The clang exe (-O2, at 85081fafd, with `scene-hook.patch`) on the user's laptop. Each run started
in full screen at 800x600 from a fresh user folder (`GTASA_SCENE_USERDIR`), with D3D9, OpenGL or Vulkan
(`GTASA_SCENE_RENDERER`), on the GTX 1050 (`gta_sa.exe`) and the HD 630 (another name). grove-noon then changed the
resolution in play to 1920x1080, 1024x768, 1280x1024, 800x600 and 1920x1080 (`GTASA_SCENE_MODES`). At each mode the
game's frame and a GDI capture of the screen were taken. Five more scenes ran on the GTX 1050 at 800x600 and after a
change to 1920x1080. Results: docs/linux-port.md, "On real Windows, against D3D9".

**Found.** No renderer differs from D3D9 (8x8 0.2-0.9). The user's lit rectangle (#4780) doesn't happen on current
main, at any mode, on either GPU. The screen captures differ only by PC's gamma ramp, which RWMBR applies at the swap
and D3D9 leaves to the display's hardware ramp. Nothing needed a fix.

**Stopped early.** The coordinator asked me to stop using the laptop while the menu scene was running. My last run's
game, PID 10568 (Vulkan, the menu scene, started at 07:39:34), was left running there when the permission check
denied stopping it. The coordinator is handling it. Not run: the menu, HUD, env-map, interior, underwater and
post-effect scenes on the GTX 1050, and every scene but grove-noon on the HD 630. The user's own clang exe in
`C:\gtasa-test\game-clang` is backed up in `C:\gtasa-test\backup\rv17\gta_sa.exe` and still has to be put back. The
hooked test exe and `rv17intel.exe` are there now.

**Finished** (later the same day, once the laptop was free again). These ran: the menu, HUD, env-map, interior,
underwater and fx-* scenes on the GTX 1050, and fourteen scenes on the HD 630. Each was compared with D3D9 at 800x600
and after a change in play to 1920x1080. Again no renderer difference: every value over 1 is the grain, the sea's
moving surface, CJ's pose, or a police helicopter that came into one GL run. One HD 630 start crashed in WinMain:
PC's `isAlreadyRunning` dereferences `RsGlobal.ps` while it is NULL when the previous game is still exiting. That's a
harness race plus PC's own bug, and it isn't the renderer's. The harness now waits for the last game to exit, and
the re-run matched. The user's exe is restored in `C:\gtasa-test\game-clang` (sha256 7cafac3d..., the backup's), and
`rv17intel.exe` and my `gta_sa.pdb` are removed. Table: docs/linux-port.md, "On real Windows, against D3D9".
