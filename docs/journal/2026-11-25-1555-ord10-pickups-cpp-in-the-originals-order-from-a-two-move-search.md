# 2026-11-25: #3750 (ord10) pickups.cpp in the original's order, from a two-move search

**Asked:** #3750, ord8's ~99 left out of place. Follows #4140 (the joined order model, its one-move search, and
`reorder.py --order`; docs/journal/2026-11-25-1535-ord10-*).

**Baseline:** 34c06c4c2, `matches`, `link7.py --compare` 143 of 11735 out of place.

## Done

- **A two-move search** (`search10.py --pairs`, scratch): each function the model puts out of place, at every place
  (allowed to cost one), then each function out of place after that, at every place. Of the 44 units #4140 left out
  of place, 30 were searched (600 seconds each): two leads, pickups.cpp and Population.cpp.
- **pickups.cpp 1 to 0, same bytes:** CPickup::ProcessGunShot and CPickup::Remove right after CPickup::Update. Remove
  was held on CPickups::GetUniquePickupIndex, which is defined after it. ProcessGunShot comes ahead of it. Only Remove
  after Update (Android's place, pickups.cpp:931) gives 2. Checked with #4140's `reorder.py --order`, copied in for the
  run only, so this PR doesn't depend on that one. `link7.py --compare` gives 143 to 142.
- **Population.cpp, not done:** the search's move (AddToPopulation right after AddPed, Android's neighbourhood) has to
  cross the mid-file `#include "../Vehicles/WaterLevel.h"` that AddToPopulation needs, so it doesn't compile.

## Next

- The two-move search over the other 14: Ped.cpp, streaming.cpp and TaskAnims.cpp were still running, and TaskBasic.cpp,
  TaskCar.cpp, TaskCarUtils.cpp, TaskCollisionResponse.cpp, TaskEmergencyServices.cpp, TaskGoTo.cpp, TaskJumpFall.cpp,
  TaskSecondary.cpp, text.cpp, Automobile.cpp and WaterLevel.cpp weren't reached. Its scratch is backed up to ~/.cache/gtasa-maintainer/ord10/srchp/.
