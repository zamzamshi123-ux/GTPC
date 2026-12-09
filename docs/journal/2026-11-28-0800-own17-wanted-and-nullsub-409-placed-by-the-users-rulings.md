# 2026-11-28: #3750 (own17) Wanted's run and nullsub_409 placed, by the user's rulings

**Asked (maintainer, with the user's rulings on own17's two decisions,
[2026-11-28-0530-own17-*](2026-11-28-0530-own17-census-of-the-17-aedoor-in-libgtasas-order-and-the-two-decisions.md)):**
1. Wanted's WorkOutPolicePresence: "Accept, untagged". The original's layout is the evidence. Land the fitted order and
   `#include "Placeable.h"`, with a comment saying they're placed by the original's layout, not libGTASA's.
2. PlayerPed's nullsub_409: "Accept as FAKEMATCH". The dead call `if (0) LOSBlockedBetweenPeds(NULL, NULL);`, tagged,
   under a new cleanup issue.

**Done:**
- **Wanted.cpp:** `#include "Placeable.h"` right after Wanted.h. WorkOutPolicePresence, UpdateCrimesQ,
  CanCopJoinPursuit(CCopPed *, uint8, CCopPed **, uint8 &), IsClosestCop, ComputePursuitCopToDisplace and
  RemovePursuitCop(CCopPed *) are defined, in that order (libGTASA's among themselves), just ahead of ReportCrimeNow.
  Both get a comment that the original's layout places them. Untagged.
- **PlayerPed.cpp:** nullsub_409's body is the dead call, tagged `// FAKEMATCH (#4323)`. #4323 (`cleanup`, `ai`) says
  what's invented (the call, its callee), what's proven (the place and the bytes) and what was ruled out (an empty inline).

Same bytes: Wanted 33 of 33 own functions, PlayerPed 68 of 68 (own17's ownbytes.py on the units). Neither unit has a
count-fragile function, and no header changes.

## Numbers

| main 71dac1999 → this branch | own out of place | copies out of order (seq2) | LINK 7 image, bytes differ (patched) |
|-|-|-|-|
| measured | 15 → **13** (9 → 7 objects) | 354 → 354 | 202,375 → **194,725** (200,366 → 192,716) |

The two give 7,650 bytes, as in own17's trial on 05fc11ddc. `.bss`: bssdump 0 of 473 objects differ. Count windows
(`count-windows.py --shifts -2:2`): all 19 count-fragile functions match at 0, with the rooms as main's.

Gates: see the pull request.
