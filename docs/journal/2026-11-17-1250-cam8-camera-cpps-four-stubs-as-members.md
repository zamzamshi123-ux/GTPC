# 2026-11-17: cam8, Camera.cpp's four asm-only copies as members

**Done.**
- 509880 / 509890: `CPad::DisableControlsCamera` / `EnableControlsCamera`. #3029 put them in Pad.h's class and
  CamControl calls them, so Camera.obj already emits both copies. They are accepted here with no source change.
- 509860: `CPad::GetVehicleMouseLook` (`cmp word [ecx+2Ch]` is NewState.m_bVehicleMouseLook). libGTASA declares it in
  Pad.h with no body. Ours is the same bodyless declaration (+1), defined `inline` in Camera.cpp, which has the copy.
  Process_FollowCar_SA's mouse-look test calls it.
- 5098e0: `m_pEntLockOnTarget != NULL` as a CPed member with a placeholder name, `sub_5098E0`. It is a bodyless
  declaration in Ped.h (+1), defined inline at the end of Camera.cpp, and Process_Rocket's mouse test calls it.
  Nothing names it, so it is tagged FAKEMATCH (#2977).
- Room: `CPad::DisableControlsShortCut` is now bodyless, as Android's Pad.h declares it. Its inline body is in
  gamelogic.cpp, the one unit that calls it and has its copy (441100). An in-class body costs 3 and a bodyless
  declaration 1, so this frees 2. Pad.h's net change is -1 and Ped.h's is +1. Camera.cpp, ControllerConfig.cpp,
  Stats.cpp, Init_overlay.cpp (all four read both headers), PedGroup.cpp (Ped.h only) and carctrl.cpp all matched.
  The full build matches.

**Learned.**
- #3030 found that Camera.cpp has no room up: 518500's "BUSTED" sits at 0. So a header addition there needs a matching
  removal ahead of 518500. Turning an in-class body into a bodyless declaration frees 2 (inline body in the one .cpp
  that has the copy). That counts as a removal only where Android's header also has no body. Pad.h has more of these:
  ShockButtonRJustDown (Planes.cpp, 6c8e00), and GetMsWheelForward and GetMsWheelBackward (Frontend.cpp,
  572e60/572e50; both moved together before #3030 and matched). This is the lever for #2913's two CPad members.
- The four units' joint window is about the TOTAL shift of Pad.h and Ped.h together, since every key symbol comes after both
  headers. On 386cc55eb (before #3030), Pad.h +2 with Ped.h +1 matched everywhere; Pad.h +3 with Ped.h +2 failed only
  Camera.cpp (518500, 51a740).
- After a build that fails, `build/gta_sa_original.exe` is broken too (its sha256 changes). Copy
  `deps/compact/gta_sa_compact.exe` over it before any try-func sweep, or the sweep reads false failures.

**Not done.** Nothing left of the four.
