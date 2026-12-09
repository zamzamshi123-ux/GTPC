# Static initialisers: the leftover blocks that the data settles (#383, #384)

**Done:** 39 initialisers and atexit functions (32 and 7), each in the file whose data holds it.

- By `.bss` (a file's plain globals come before its block): AudioFileQT.cpp's `84cb50` (right after `g_quickTimeLoaded`),
  and `8544d0`, whose store follows CPlantSurfPropMgr's statics, so it's Android's VU/CustomGrassPipe/PlantSurfPropMgr.cpp,
  new and code-less (the class's functions and statics are in PC_PlantsMgr_overlay.cpp here). PtrList.cpp's six
  (`84e3e0`-`84e480`), as docs/symptoms/2026-11-11-0730-* had worked out.
- By `.rdata` (a file's header constants start its own): AEMP3BankLoader.cpp's six (`84c600`-`84c6a0`, between
  AEBankLoader's strings and its own), UserTracks.cpp's `84cd40` (after AETwinLoopSoundManager's vtable, before its GUIDs),
  and AERadioTrackManager.cpp's five (`84cb70`-`84cbf0`): their `3.6, 50` sit right before its `0.005` (`85f394`), so the
  file includes handlingMgr.h before Camera.h, as Android's does through AERadioTrackManager.h and AEVehicleAudioEntity.h.
- By Android's includes: AEDoorAudioEntity.cpp's `84c520` (Door or Explosion by the data; only Door reaches Camera.h, through
  Physical.h, Entity.h, ModelInfo.h and BaseModelInfo.h).
- TaskJumpFall.cpp's six and four climb col models (`852950`-`852a70`) and their atexit functions (`856960`-`856990`)
  compiled from the file as it was, as did ScanToGrabSectorList's `matTestForEdge` destructor (`8569a0`),
  RcbanditCheck1CarWheels's `matW2B` (`856a10`, Automobile.cpp) and TimeCycle.cpp's bare `ret` for `m_BelowHorizonGrey`
  (`8564b0`, keyed by its initialiser's global).
- AEVehicleAudioEntity.cpp's `84cd70`: Camera.h first and handlingMgr.h's `3.6f` before `50.0f` (the new symptom file).

**Left:** blocks with two candidates (`84d330` AEWaterCannonAudioEntity or AEWaveDecoder, `84e110` MapStats or
ModelIndices, `84f440` one of InteriorBathroom/Bedroom/Group/HotelRoom, `84f9a0` netload or network), `850dd0` (no file
between Ped.cpp and PedAttractor.cpp), units with fresh claims (`852380` TaskCollisionResponse #257, Collision.cpp's
`855ff0` and `856000` #17), `856010`/`856020` (ProcessColModels' statics, a draft), `856c90` (the C runtime's), and the
13 `atexit`-only initialisers with bare-`ret` functions, which have no key.
