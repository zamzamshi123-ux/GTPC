# 2026-12-01: Entity.obj's CRect::Add in place, loadingscreen.h out of the eighth `.pch` (#4475)

**Done:** Entity.obj's last copy out of order, CRect::Add (5327f0), is in place, with the same bytes and `.bss`. The
lever is the `.pch` list (the user's go-ahead of 2026-12-01 for measured `.pch`-list changes, as standing approval (2)
has it for the maintainer's agents) plus two copies-only include lines (12:43Z ruling). The proposal is `rw1`'s
(#4475 7290975304); this lands it on main 679c12c5f with the full gates.

- `src/Game/precompiled_vtimer.h` (VTIMER_PCH_UNITS: AEUserRadioTrackManager, Entity, Frontend, PostEffects):
  - loadingscreen.h out. It brought sprite2d.h and so Rect.h into the `.pch`, so CRect::Add's copy came out at Rect.h's
    `.pch` offset, ahead of every copy of the headers Entity.cpp parses itself.
  - Vector2D.h right after Vector.h, as the maths header has it. Without it, Rect.h's records in the unit's own IL push
    CTimer::GetTimeStepInSecondsNonClipped (5328a0) ahead of Camera.h's frustum getters again (the row fpc's header
    order placed). Vector2D.h anywhere ahead of Timer.h gives 0 (`rw1` tried 5 slots); after Timer.h gives 1.
- `src/Game/Core/Entity.cpp`: `#include "Placeable.h"` and `#include "../Maths/Rect.h"` ahead of Entity.h, Rect.h's old
  line gone. The original's copy run places both: Placeable.h's HasFullTransform (5327e0), CRect::Add (5327f0), then
  ColModel.h's GetBoundOffset (532850, through Entity.h). Both are needed: Rect.h alone ahead of Entity.h puts Add ahead
  of HasFullTransform (1 out).
- tools/build.py's and gen-ide.py's descriptions of the eighth header; ide/ needs no change (`gen-ide.py --check` 0).

The other three units compile under the changed header with their text untouched; their objects keep their bytes,
`.bss` and copy order (table below).

Measured on main 679c12c5f (main, then the change, in the same worktree, each run serial):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe matches config/gta_sa_normal.sha256) |
| copies out of order (cen6) | 43 in 17 objects | **42** in 16 (Entity 1 -> 0, nothing new) |
| pairreg | | fixed 1 (CRect::Add / GetBoundOffset), regressed 0 |
| own functions out of place | 0 | 0 |
| `.text` in place (link7.py) | 0x42a620 | **0x42a6eb** |
| objects at the original's address | 866 of 883 | **867** of 883 |
| LINK 7 image (`--link-only --link7`) | 4,153 bytes differ | **3,886** (-267, Entity.obj's) |
| strict | 19,959 exact, 0 SUSPECT | **19,973** exact, 0 SUSPECT |

Also as main's: try-func --all 0 failed; `--nonmatching` builds; check-relocation 0 bytes unexplained; data coverage
0x0 of 0xc3; 12,875 non-`.text` symbols, none moved; `.bss` (bssdump) 0 of 1,036 objects differ (PostEffects.obj's
dump differs only in the `.bss` section's index, 193 -> 191); cwprobe --full the same maps (all -9..+14, every joint
room as main's); `count-windows.py --shifts -2:2 --check` passes, output identical to main's (no VTIMER unit hosts a
count-fragile function); `gen-ide.py --check` 0.

objcmp: the four VTIMER objects differ only in cl's numbered labels (`$L`/`$T` EH funclets and unwind tables). Every
function in them has the same bytes and relocations at the same offsets (Entity 194, AEUserRadioTrackManager 109,
Frontend 78, PostEffects 100); Frontend and PostEffects only reorder unselected copies, and Frontend's one row
(CMousePointerStateHelper(), FAKEMATCH #4262) is unchanged.
