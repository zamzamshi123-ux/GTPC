# 2026-11-20: realpch, seven files' stand-in classes replaced by their headers

**Done:** the second step towards the original's real precompiled header. Game.cpp, Main.cpp, gamelogic.cpp,
entryexits.cpp, Frontend_PC.cpp, PopCycle.cpp and VisibilityPlugins.cpp had 27 stand-in definitions, of 16 classes that the
candidate headers of the precompiled header define (docs/decompiling.md#a-real-precompiled-header): C3dMarkers,
CCover, CEntryExitManager, CGenericGameStorage, CLoadingScreen, CMirrors, CPlantMgr, CPools, CRenderer, CShopping,
CSpecialFX, CStreaming, CStuntJumpManager, CTagManager, CTxdStore and CWeather. Each is gone, and the file includes
the class's own header instead (specialfx.h, Renderer.h, cover.h, entryexits.h, GenericGameStorage.h, loadingscreen.h,
PC_PlantsMgr.h, Pools.h, shopping.h, Streaming.h, stuntjump.h, tag.h, TxdStore.h, weather.h). Their other stand-ins,
of classes no candidate header defines, stay.

**Learned:** the real headers already declare everything the stand-ins had, and every function of the seven files
compiles to the same bytes (try-func on each, then the gates), so nothing had to be paid: none of the seven is a
count-fragile unit, and their `.bss` keeps its order (data-coverage.py's figures are unchanged).

**Next:** the header clashes a precompiled header shows: UserTracks.cpp's `CFileMgr::GetCurrentDirectory` against
windows.h's macro, TexturePool.cpp's `_RwD3DDevice` once rwcore.h is precompiled, and Pools.cpp's `CPools::GetObject`
once GenericGameStorage.h (which includes windows.h) is.
