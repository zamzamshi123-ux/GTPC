# 2026-12-04: (num4) the stats' numbers named (#4452)

Stats.cpp's literals are table sizes, the stats' full scale and the rating tables.

## Done

- `Stats.h`: `NUM_STAT_MISSIONS` (TimesMissionAttempted, by mission number), invented.
- Stats.cpp's definitions and loops use the names the header can't: `MAX_REACTION_STATS`, `PEDTYPE_LAST_PEDTYPE`
  (PedsKilledOfThisType) and `NUM_RADIO_STATIONS` (FavoriteRadioStationList); Stats.h keeps those two numbers with a
  comment, as it includes neither PedType.h nor RadioStations.h.
- `STAT_CAPPED_MAX` for the stats' full scale of 1000: the skill and body modifiers' `stat / 1000` and
  `1000 - BASE_*_LEVEL`, UpdateStatsWhenWeaponHit's skill test and the respect cheat's total. The same token after
  preprocessing, so the same bytes.
- `sizeof(LastMissionPassedName)` for Init's memset.

## Decided

- Comments in place of names: the criminal ratings' thresholds and FindMaxNumberOfGroupMembers' bands (tables in
  if-chain form), FindCriminalRatingNumber's weights, the ms/minutes/hours conversions, BEST_STUNT's values (the insane
  stunts) and the text keys' three-digit padding.
- FavouriteVehicle, FavouriteWeapon, MoneySpent, MoneyLost, BiggestWin and BiggestLoss have no users in PC's code:
  their sizes stay as the original's, with a comment.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: Stats.cpp 267 → 235 counted literals.
