# 2026-12-01: #4475 (pchC) an eleventh precompiled header for carai and shopping

**Done:** `rw3`'s `.pch`-list proposal (#4475 7291351230), landed under the user's 2026-12-01 decision that lets zsrv's
agents open measured `.pch`-list changes. Two copies come in place, with the same bytes and `.bss`:

| object | form | copies out (seq2) |
|-|-|-|
| carai | moves from TLATE_PCH_UNITS to the **eleventh header** `precompiled_mtimer.h` | 2 → 1 |
| shopping | moves from precompiled.h to the same header | 1 → 0 |

- `src/Game/precompiled_mtimer.h` is precompiled_tlate.h's 23 headers with two moves: Timer.h right after matrix.h
  (tlate has it after tag.h), and shopping.h ahead of Streaming.h. No header is added or dropped. Same "made and
  used as EMPTY_PCH_HEADER is" wiring as #4610: `MTIMER_PCH_HEADER`/`MTIMER_PCH_UNITS` and `second_pch_header` in
  tools/build.py, and `MTIMER_PCH_THROUGH`/`MTIMER_PCH_UNIT` (`gtasa_mtimer.pch`) in tools/gen-ide.py. ide/ is
  regenerated.
- The name follows precompiled_vtimer.h's ("Timer.h after Vector.h"): here it's Timer.h after matrix.h.

## Learned

- **carai.obj:** CEntity::SetStatus (41bd60) came ahead of CTimer's GetPreviousTimeInMilliseconds, GetTimeStep and
  GetTimeElapsedInMilliseconds (41bd20 on main). With CTimer's records right after matrix.h's, SetStatus comes after
  them, as in the original.
  - Timer.h after color.h, Quaternion.h, TxdStore.h, AnimManager.h or Renderer.h gives the same. After Draw.h or
    earlier it gives 3; after CutsceneMgr.h or later it gives 2 (`rw3`'s sweep).
  - The copy still out is GetTimeStep ahead of GetTimeElapsedInMilliseconds. That's Timer.h's own text order, which
    other units need.
- **shopping.obj:** CShopping::GetPriceSectionName (49aa70) comes ahead of CStreaming::SetAnimationsAreDeletable, the
  original's order, once shopping.h's records precede Streaming.h's.
  - precompiled.h with that one move gives the same.
  - shopping.h parsed by the unit itself changes its `.bss`, because CShopping's statics reorder.
- **Why a new header:** changing precompiled_tlate.h itself costs AERadioTrackManager.obj a copy (0 → 1).
- **Count windows:** 41da30 (UpdateCarAI) and 49b6a0 (LoadStats) have the same room under the new header as on main,
  `cwprobe --full`: carai -31..+32, shopping -31..+26.

## Measured

On main 679c12c5f, against this change on it (a later fast-forward to 173fef994 touches only tools/link7.py, tools/ide.py, ide/README.md and port/: build, LINK 7 and the image re-run there give the same numbers):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal e995938f1bcf7766 | the same |
| copies out of order (seq2) | 43 in 17 objects | **41** in 16 objects |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 2, regressed 0 |
| LINK 7 image (`--link-only --link7`) | 4,153 bytes differ | **4,053** (-100) |
| LINK 7 `.text` in place | 0x42a620 (99.94%) | 0x42a66b (99.94%); other sections 100% |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- strict: 19,963 byte-exact, 0 SUSPECT.
- objcmp: only carai.obj and shopping.obj change `.text` order. Three RenderWare objects differ only in
  timestamp/debug bytes.
- newsyms: 12,875 non-`.text` symbols, none moved.
- `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes.
- `gen-ide.py --check` and `check-build-tools.py`: exit 0.
