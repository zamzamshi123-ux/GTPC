# 2026-11-06: FurnishBedroom from source

**Done:** `Interior_c::FurnishBedroom`, `Interior_c::Bedroom_AddTableItem` (`sub_593f10`, listed under Interior.cpp) and
`InteriorGroup_c::Init` (`sub_5947e0`, listed under InteriorBedroom.cpp) match (#190). `src/Game/Interiors/` has the class
headers now, from Android's, whose offsets agree with this binary as far as these use them.

**Learned:** Android's `switch` on the wall is an `if` chain here, `pos >= 1` is `pos > 0`, `infoType` is set first in each arm,
and the random comparisons have the call on the left. `GetRandomNumberInRange` divides by 32768 here, not 65536. A negative
range times the random number, with a `sub`, is the compiler's own folding of `min + (int)(num * (max - min))`.

**Decided:** swapped `g_furnitureMan` and `g_subGroupStore` across `asm/`, rather than a false name in `src/`. Other interior
chunks need that, so they're waiting for this pull request.
