# 2026-11-19: dat2, `.bss` of eight more game files in the original's order (#2746)

**Done:** eight files' `.bss` defined so that the precompiled header gives the original's order, then placed.
AERadioTrackManager.cpp's section had been placed already, with only its header constants, so `data-rows.py --grow`
moved its row to the new start. `data-rows.py bss` placed the rest.
- **AERadioTrackManager.cpp** (b61d78-b62c8c): `CAERadioTrackManager`'s 32 statics, which only the header declared, are
  defined in Android's order. The original has them in exactly the reverse, the four history arrays first.
- **jpeg.cpp** (bd0160-c02b9c, with the 0x32000-byte `jpegBuffer`): `g_tmp_buffer`, `g_tmp_buffer_size` and
  `g_tmp_buffer_offset` are defined ahead of `jpegBuffer`. The original has them after it, not in another file.
- **Shadows.cpp** (c403d8-c4b6b4): `RenderBuffer`'s two counters are defined first, then the textures in reverse, then
  `ShadowsStoredToBeRendered` and `pEmptyBunchList`.
- **lights.cpp** (c8865c-c88728): `Lighting` ... `NumExtraDirLightsInWorld` are defined in reverse.
- **train.cpp** (c37fec-c38064): `NumTrackNodes`, `pTrackNodes` and `StationDist` are defined ahead of `CTrain`'s statics,
  and `Camera.h` is included first.
- **AEPedAudioEntity.cpp** (b61384-b613d0): `Camera.h` is included first. The 4 bytes at b61388, between
  `AE_JETPACK_MASTER_VOLUME` and the header constants, are a placeholder named under #3299,
  `static int32 pedAudioUnreferencedWord = 0;`. The plain globals come before the statics set to 0, and only a static
  set to 0, defined after that one, lands there.
- **fluff.cpp** (c6e988-c716a8): a placeholder, `fluffUnreferencedWord`, is defined after `deletingEscalator`.
  - `CEscalators::aArray` is 8-aligned at c6e9a8, so the section starts 4 bytes ahead of `deletingEscalator`.
  - credits.cpp's row gave up those 4 bytes of its fill (20 to 16 bytes), and the asm file was made to start at c6e988 before the section was placed.

**Learned:**
- Under the precompiled header, a static set to 0 comes after the plain globals and before the header constants, as
  it does without one.
- **Blocked by their own headers' inlines:**
  - gangwars.cpp, by gangwars.h's `GetTerritoryUnderControlPercentage`. It's called from Stats.cpp, which has the
    count-fragile `ConstructStatLine`, and from script12.cpp.
  - entryexits.cpp, by entryexits.h's four getters and setters.
  - loadingscreen.cpp, by loadingscreen.h's `IsActive`.
- **Need declarations added to shared headers** (left for a pull request of their own, as such changes move counts):
  - gamelogic.cpp, for Android's `ShortCutDropOffForMission`, `ShortCutDropOffOrientationForMission` and
    `MissionDropOffReadyToBeUsed`. These are the original's 9a0-9ab and 844-84b.
  - carctrl.cpp, for Android's `MiamiViceCycle` and `LastTimeMiamiViceGenerated`, and `gpTestCar`/`gpPhysicsCar`.
  - MemoryMgr.cpp, for Android's `m_bMallocHintDebugging`, `m_minLargeAllocation`, `m_largeAllocation` and
    `m_idCapture`. These are the 16 bytes at c87b20.
- **ModelInfo.cpp (a9b0c8-b4c2d8, 0xb1210 bytes) has only `MIN_HORIZONTAL_ACCEL`** in the original, not handlingMgr.h's
  constants.
  - Ours gets those through `Vehicles/Vehicle.h`, which it includes only for `eVehicleType`.
  - Android has that enum in VehicleModelInfo.h, and its ModelInfo.cpp doesn't include Vehicle.h.
  - Moving the enum, and defining `ms_modelInfoPtrs` before `ms_lastPositionSearched`, should give the original's section.
- **RenderWare's sections** are VC6's, whose C1 orders `.bss` by its own scheme. bss-order.py doesn't model that, and
  the original interleaves some files' statics with other symbols. Not attempted.

**Gates:** see the pull request.
