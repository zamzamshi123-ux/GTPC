# 2026-11-20: dat7, Android's Globals.cpp and gangwars.cpp's `.bss` (#2746)

**Done:**
- **Globals.cpp (new, data only):** the 32 bytes of `.bss` at b72940-b72960, between Game.cpp's and the next unit's,
  are Android's Globals.cpp. Six dwords (`gPerfCounter1` to `gpTraceObject`), then `gbLARiots`,
  `gbLARiots_NoPoliceCars`, `gbBigWhiteDebugLightSwitchedOn`, the two road-group flags, `gbDebugStuffInRelease` and
  `gGameCracked1`/`gGameCracked2`, in Android's order to the byte. Its `.data` is the two `1.0f` floats at 8cd060
  (`gfLaRiotsLightMult`, `gfTommyFatness`). The `.bss` is in definition order, not reversed, so every global there
  carries an initialiser of zero ([2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)).
  The unit has an empty `config/data/Game/Core/Globals.csv`, as Menus.cpp's did, so build.py links it before
  data-rows.py places anything.
- **gangwars.cpp** (96ab28-96abd4): Android's 27 definitions, in Android's order. The original is the plain ones
  reversed, then the eight with `= 0` in definition order: `bGangWarsActive`, `bTrainingMission`, `bPlayerIsCloseby`,
  `bCanTriggerGangWarWhenOnAMission`, `NumSpecificZones`, `RadarBlip`, `TerritoryUnderControlPercentage` and
  `bIsPlayerOnAMission`. gangwars.h already declared them all, so no unit's count moves.

**Found and left:**
- **ColAccel.cpp** (bc4090-bc40bc) comes out in the original's order with Android's definitions and `= 0` on the
  seven the original has last (`m_iCacheState` to `m_iNumColBounds`). Its section can't be placed, though:
  FAKEMATCH #3017's `unusedColAccelItem` puts 32 bytes after the header constants, where the original has 4, and
  that runs over FileLoader_overlay.cpp's `tempBuffer` (bc40d8). It waits on #3017.
- **IplStore.cpp** (8e3ef8-8e3fb8) comes out in order with `ppEntityIndexArray` defined ahead of
  `numEntityIndexArrays` and `m_onlyBB = false`. data-coverage.py says all its 228 bytes differ, though. The section
  sits in the raw tail of the exe's `.data` (below 8e4000), the same as eecdstream_osw.cpp's start (8e3fe0), and the
  check doesn't take that tail as `.bss`. Left for the tool.
- **eecdstream_osw.cpp** runs forward from 8e3fe0, apart from a gap at 8e400c, so it would need initialisers on all
  thirteen. Not tried.

**Gates:** see the pull request. data-coverage.py on 0b438ac86 before and after: `.bss` 0x10b00 bytes in 45 files to
0x10a34 in 43, `.data` 0x1c93 in 40 to 0x1c8b in 40.
