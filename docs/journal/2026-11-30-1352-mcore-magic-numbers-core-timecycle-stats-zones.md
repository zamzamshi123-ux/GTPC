# 2026-11-30: (mcore) magic numbers: the time cycle, the stats, the zones and the file loader (#4543, part of #4452)

## Done

- `Core/TimeCycle.h`: `NUM_TIMECYCLE_HOURS` (8, the day's time samples) and `NUM_TIMECYCLE_WEATHERS` (23, eWeatherType's
  WEATHER_LAST), for the 49 colour tables' `[8][23]` in the header and in TimeCycle.cpp, aTimeSamples' 9 (hours + 1),
  GreyValuesDuringDay, the extra colours' `% 8` and `/ 8`, and CTimeCycle::Initialise's two loops (Init_overlay.cpp).
- `Core/Stats.h`: `FIRST_INT_STAT` (120, the int stats' enum now starts at it and the `index - 120`s use it),
  `MAX_INT_STATS` (223, StatTypesInt), `STAT_CAPPED_MAX` (1000, the capped stats' top, energy's overflow into fat and
  the help messages' maximum) and `MAX_STAT_MESSAGES` (128).
- `Core/zones.h`: `MAX_NAVIGATION_ZONES` and `MAX_ZONE_INFOS` (380), `MAX_MAP_ZONES` (39), and the visited grid's
  `ZONES_VISITED_GRID_SIZE` (10) and `ZONES_VISITED_CELL_SIZE` (600). zones.cpp's gang loops use PedType.h's
  `NUM_GANGS`.
- `Core/FileLoader.h`: `FILELOADER_LINE_LEN` (512, ms_line). Init_overlay.cpp's handling.cfg reader passes
  handlingMgr.h's `MAX_KEYWORD_LENGTH` and `VT_MAX` to FindExactWord (its 14 and 210).

About 160 literals, all invented names (`// real name unknown`): Android has the literals.

## Decided

- Stats.h's other arrays (PedsKilledOfThisType[32], FavoriteRadioStationList[14], FavouriteWeapon[57]) keep their
  literals: the matching names (PEDTYPE_LAST_PEDTYPE, NUM_RADIO_STATIONS, ...) would need new includes in Stats.h,
  whose readers include the count-fragile units.
- CZoneInfo's aGangStrengths[10] stays for the same reason (zones.h doesn't see PedType.h).
- The criminal rating's thresholds, the stats screen's lines, and the zones' world bounds (±3000 as ints) stay.
- LoadCollisionFile's tags stay: ColModel.h (Collision's) names COLL, COL2 and COL3 but not COL4, and model 508's
  door count keeps its comment's number.
- Init_overlay's and FileLoader's data-file column numbers (`case 3:` ...) stay: they are timecyc/ide/ipl columns.

## Next

- Left in Core (#4543): Init_overlay's and FileLoader(_overlay)'s loaders, Main/Game, LoadMonitor, cutscenecamera,
  KeyGen (a CRC table), Clock (time arithmetic) and the small units.
