# 2026-12-02: grove-hud's missing radar was the intro mission's flashing radar, not Vulkan (#4791)

**Done.** The scene hook (`port/linux/tools/scene-hook.patch`) now sets `CHud::m_ItemToFlash = -1` every frame with
the other per-frame holds, so a HUD scene has no flashing item. docs/linux-port.md says so where it lists the hook's
holds.

**Learned.** #4791 had the radar missing in grove-hud on RWMBR's Vulkan with lavapipe (the port and the -O0 clang exe)
and drawn on RADV, GL ES 2 and the -O2 clang exe. That looked like an undefined value in the Vulkan backend's Im2D
depth state. It isn't one:

- A Debug (-O0) port built from be6a2e7a2 had no radar on **GL ES 2 either**. So the backend wasn't the cause.
- A temporary print in `CHud::DrawRadar`'s caller showed `m_ItemToFlash` 8 (`HUD_FLASH_RADAR`) once the scene was
  ready. The new game's intro mission flashes the radar (FLASH_HUD_OBJECT), and `CHud::DrawRadar` returns early when
  `!(CTimer::m_FrameCounter & 8)`. That's 8 frames of 16. side-by-side.py writes the test pad's `screenshot` line when
  the hook says ready, and the game takes the shot at whatever frame it reads the line. So whether the frame has a
  radar depends on the build's frame rate: -O0 against -O2, lavapipe against RADV.
- With the flash cleared (a temporary env switch), the -O0 port drew the radar on Vulkan (lavapipe). Its GL ES 2 and
  Vulkan frames then differed by 0.1 in 8x8 means (0.2 mean |A-B| over the whole frame).
- The -O0 clang exe (`modern.py --link`, with rv14's hook from PR #4732 plus the hold) under wine, Vulkan on lavapipe,
  `side-by-side.py matrix --only clang-vulkan --scene grove-hud`: the radar is drawn. A run without the hold happened
  to land on a radar frame too, which fits a 50/50 flash.
- `m_ItemToFlash` is read only by the HUD (radar, armour, breath, health). Scenes without the HUD can't change.

No uninitialised value was found in rq/vulkan's depth state: `GLState` has GL's defaults, `MakePipeline`'s create
infos are zero-initialised, and every depth/stencil value is dynamic state set from `GLState`. valgrind wasn't needed.

**Decided.** The fix goes in the scene hook, not src/: the flashing is the game's real behaviour (the original flashes
the radar there too), and the comparison needs a frame that doesn't depend on timing.

**Next.** PR #4732 (rv14's matrix) changes the same patch file. Whichever lands second has a conflict to take,
plus the one added line. (It landed first, while this was open: the patch was made again on top of it.)
