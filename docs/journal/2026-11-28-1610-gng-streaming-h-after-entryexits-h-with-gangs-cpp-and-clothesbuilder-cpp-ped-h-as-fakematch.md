# 2026-11-28: #3751 (gng) Streaming.h after entryexits.h, with Ped.h in Gangs.cpp and ClothesBuilder.cpp as FAKEMATCH

**Asked (maintainer, with the user's ruling, 2026-11-28):** land E2 from gng's journal (#4327,
docs/journal/2026-11-28-1420-gng-*), with both include lines tagged FAKEMATCH under a new cleanup issue.

**Done:**
- **precompiled.h:** Streaming.h moves from after TxdStore.h to after entryexits.h, with a comment pointing at the
  journal. The move keeps every unit's symbol count. Backing: the original's copy order in IplStore.obj (Streaming.h's
  copies after script.h's GetMissionEntities) and pathfind.obj (RequestPathRegion after CNodeRoute::Add). This is the
  one place in the list that meets both and shopping.obj's bound.
- **Gangs.cpp:** `#include "Ped.h"` after Camera.h.
- **ClothesBuilder.cpp:** `#include "../Peds/Ped.h"` ahead of OctTree.h.

Both include lines are `// FAKEMATCH (#4331)`. What's proven is the original's own IL ahead of ChooseGangPedModel (at
least about 0x4264 more than ours, relative to IplStore) and ahead of OctTree.h (about 0x5100 more). Which header
made it up isn't proven: Ped.h is one of several that fit.

**Numbers** (on main 2dec09b67, uil2's `measure.sh`, both builds from scratch):

| | main | this change |
|-|-|-|
| copies out of order (seq2) | 346 | **332** |
| own functions out of place | 13 | 13 |
| `.text` in place (`link7.py --compare`) | 0x40cc6f | **0x40d097** |
| LINK 7 image, bytes differ | 140,190 | **139,266** |
| the same, patched | 138,182 | **137,260** |
| `.bss` (bssdump.py) | - | 0 of 473 objects differ |

- **Better:** IplStore 19 → 11 copies out, pathfind 7 → 4, script7 2 → 1, CustomCarEnvMapPipeline 2 → 0.
- **The same:** Gangs.obj (ChooseGangPedModel in place), and ClothesBuilder.obj (PreInstanceClump in place, its two
  leading Streaming.h copies too).
- **Swapped:** AnimManager.obj's one held GetAnimation is the `const char *` overload now, in place of the `uint` one.
- Gangs.cpp and ClothesBuilder.cpp have no count-fragile functions. Their bytes are the same with any added header,
  and ClothesBuilder's PreprocessClothesDesc only renumbers its jump-table labels.

Gates: see the pull request.
