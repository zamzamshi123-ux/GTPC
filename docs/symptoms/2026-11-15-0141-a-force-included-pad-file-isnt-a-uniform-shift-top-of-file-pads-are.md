# A force-included pad file isn't a uniform count shift; pads at the top of the unit are

Superseded by docs/symptoms/2026-11-15-0845-count-fragile-windows-on-ab0136e52-and-430050-is-one-of-them.md, which retracts its `/FI` claim (decompiling.md#count-fragile-functions notes the retraction and keeps its header-edit refinement).

Family: tools

**Corrected** (2026-11-15-0845-*): the claim that a `/FI` pad file isn't a uniform shift is **RETRACTED**. Before #2572
the compile cache's key held the `/FI` file's path but not its contents, and copies13's sweep wrote every N to one path
(`build/c13/fi.h`), so from the second N on each unit got back the object of the first N it compiled: its 62 rows
(N 2-63) were identical. On ab0136e52, an `/FI` file of N declarations is a shift of N + 1 everywhere: 14 top-of-file
pad counts in Camera.cpp, ControllerConfig.cpp and Init_overlay.cpp, at the windows' edges, gave what the `/FI` file
of one declaration fewer gives, and 5f8180 matches at `/FI` N = 63 (shift 64) as at 64 top-of-file pads. What still
holds: the top-of-file sweep method itself, and the Refinement below (a header edit isn't a top shift, so sweep at the
edit's line). The windows listed under **Try** are 701e53410's: see 0845's for the current ones.

**Symptom:** a sweep of `try-func.py <unit> --flags '/FIZ:<abs>/fi.h'` with N forward declarations (`struct FiPadN;`) in
the file never found PedGroup.cpp's single count: `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180)
failed at every N from 0 to 63, and Camera.cpp's 518500 at every N as well, though `il-dump.py` showed the /FI file
moving `??0CTaskComplexSequence@@QAE@XZ` by N + 1 (so N = 63 put it back on 7 mod 64). The same 64 declarations
written at the top of PedGroup.cpp matched (63 didn't), as the 64-periodic model says.

**Try:** sweep a unit's room with declarations prepended to the .cpp itself (copies13's `build/c13/topsweep.py`, which
restores the file), not with `/FI` (retracted: since #2572 `/FI` gives the same maps). Measured that way from main 701e53410 (shift = symbols added ahead of everything):
Camera.cpp matches at 0, 2, 47-49 and 54-63; Init_overlay.cpp at 0 and 16-62; Stats.cpp's 55a780 fails at 2, 4, 7, 8,
12, 14-18, 21-26, 31-33, 37, 39, 44, 45, 47, 48, 51, 55, 56 and 63; ControllerConfig.cpp's 52fe10 at 8, 9, 11, 13, 15,
17, 19, 21, 23, 37-40 and 43-46, 50-52; EventHandler.cpp's 4c2610 at 43-51; shopping.cpp's LoadStats (49b6a0) at 62
and 63 (one or two symbols fewer than main). A header edit isn't always the same as a top shift (symptom
2026-11-15-0106), so confirm the final tree with try-func on each unit and a full build.

**Refinement (2026-11-15, #2559 after #2544):** a top-of-file window isn't a header edit's window either. A header
edit leaves the numbers of every symbol declared ahead of it alone (in Camera.cpp `TheCamera` and CTimer's statics
stayed put while everything from Frontend.h on moved -5), so the -1..-10 window measured from the top didn't hold:
518500 matched at only two top shifts, the ones that put every symbol back on the old base or +2. Insert the pads at the line of the edit instead (pads after Camera.cpp's
`#include "../Audio/AudioEngine.h"` or `"../Vehicles/Bike.h"` gave +2..+11 and +13), and sweep each unit the edit
reaches at that place.
