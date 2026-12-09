# A real precompiled header frees header-touched `.bss`, but no header list lands as the tree is

Family: data

**Symptom:** a file's `.bss` can't reach the original's order because a header's inline body reads one of its statics
(#3382: streaming.cpp, AnimManager.cpp and 20 more, about 0x91000 bytes of asm/bss). Under the empty precompiled header
the static comes out last whatever the definitions' order, and it looks as if the original's precompiled header held
that header. pchbss measured it on a2538e82d with scratch `/Yc` + `/Yu` compiles (`build.py`'s new `GTASA_PCH_FILE`).

**Try:** the header in the precompiled header does free the static, and every other one of the file's: then the `.bss`
is exactly the definitions reversed (streaming.cpp's 55 symbols, AnimManager.cpp's, Clock.cpp's 20 of 20 with no source
change). What's measured:

- `struct S {static int a, b, c, d; static int gc() { return c; }}; int S::a, S::b, S::c, S::d;` gives d, b, a, c
  with S in the unit and d, c, b, a with S in the precompiled header (hd57's result, again). An in-class body is parsed
  at the class's end, called or not, in the unit and in `/Yc` alike. A call in the unit of an inline from the
  precompiled header doesn't touch either (`int f() { return S::gc(); }` ahead of the definitions leaves c where its
  definition puts it); a reference written in the unit's own code does.
- A dynamically initialised header constant from the precompiled header (`const float B = 0.005f; const float D = B /
  16.0f;`) is in a `/Yu` unit's `.bss` only if the unit reads it. The original has Camera.h's `MIN_HORIZONTAL_ACCEL` and
  handlingMgr.h's five constants in all 285 units that include Camera.h, Clock.cpp's included, which reads none of them.
  So Camera.h and handlingMgr.h weren't in the original's precompiled header, nor anything that includes them:
  BaseModelInfo.h (whose `GetLodDistance` reads `TheCamera`), so ModelInfo.h and VehicleModelInfo.h neither.
- In the original, the statics these headers' inlines read are not at the end of the file's plain globals (where a
  header outside the precompiled header would put them): Streaming.h, AnimManager.h (`ms_numAnimAssocDefinitions` is
  first, b4ea28), PC_PlantsMgr.h, specialfx.h, shopping.h, Renderer.h, CutsceneMgr.h, pointlights.h, tag.h, weather.h,
  loadingscreen.h, FileMgr.h, entryexits.h, CustomCarEnvMapPipeline.h, Timer.h, Clock.h, stuntjump.h, TxdStore.h and
  Draw.h; VehicleModelInfo.h's aren't either, which with the point above says its inlines weren't in the PC header.
  Pools.h's and cover.h's fit either way.
- What breaks with any of them in the precompiled header, as the tree is:
  - fxEmitter.cpp's `#define SINTABEL_RADIANS` ahead of its includes (#2968) can't switch Maths.h's body once Maths.h is
    precompiled: its `__real@4222f983` (256/2pi) goes, and the build stops at the data rows. Every candidate but
    Streaming.h, Timer.h, Clock.h, Draw.h, shopping.h, tag.h, TxdStore.h and FileMgr.h reaches Maths.h.
  - the stand-in classes some files define for themselves (Game.cpp, Main.cpp, gamelogic.cpp, entryexits.cpp,
    Frontend_PC.cpp, PopCycle.cpp, VisibilityPlugins.cpp) are redefinitions; with the real header included instead
    they compile to the same code.
  - GenericGameStorage.h includes windows.h (CPools::GetObject becomes GetObjectA in Pools.cpp), FileMgr.h's
    `GetCurrentDirectory` member meets windows.h's macro in UserTracks.cpp, and rwcore.h precompiled ahead of d3d9.h
    leaves TexturePool.cpp without `_RwD3DDevice`.
  - the count-fragile functions (docs/decompiling.md#count-fragile-functions) move, as cnt foresaw (2026-11-19-1947):
    Streaming.h alone breaks 7 (518500, 51a740, 51b850, 5f8180, 4e6f60, and two not on the list: CCarAI::UpdateCarAI
    41da30 and CStreaming::RequestModel 4087e0); with AnimManager.h too, 4 (518500, 51a740, 51b850, 41da30); with Timer.h,
    Clock.h, Draw.h and shopping.h instead, 15 (all nine of AEPoliceScannerAudioEntity.cpp's, 51a740, 51b120, 55a780,
    5f8180, 41da30, 4087e0). With Streaming.h and AnimManager.h, `try-func.py --all` has no other function differ;
    the other two lists are try-func on the fragile units and the bytes a full build differs in (Game.cpp and
    TexturePool.cpp left out of the first, as they didn't compile then).
  - `count-windows.py --shifts -16:15` with Streaming.h alone: Camera.cpp's four match together only at -13 (518500
    -16..-6 and -4, 51a740 -13..-1, 51b850 -16..-13 and +12..+15, 51b120 -16..+11), AEPoliceScannerAudioEntity.cpp's
    at +1..+15, and 5f8180 at none of the 32. The other fragile units keep 0 in their windows.

So no header list lands without re-paying those functions with backed declarations, and none that reaches Maths.h
lands before #2968 has one SinTabel body.
