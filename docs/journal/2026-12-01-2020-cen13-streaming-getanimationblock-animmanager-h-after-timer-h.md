# 2026-12-01: #4475 (cen13) streaming's GetAnimationBlock: AnimManager.h after Timer.h, carctrl.h ahead of Entity.h

**Done:** one more of streaming.obj's head-run copies is in place, with the same bytes and `.bss`.

- `src/Game/precompiled_streaming.h`: AnimManager.h moves to right after Timer.h, followed by PC_PlantsMgr.h (moved up
  from after Streaming.h) and player.h. streaming.cpp parsed player.h itself before, after the run, and it has no copy
  in the run.
- streaming.cpp's existing carctrl.h line moves to right ahead of Entity.h's. Android's streaming.cpp has the same
  relative order (:40, :44).
- tools/build.py: only the STREAMING_PCH_UNITS comment changes.

## Learned

- **The original's run.** It has CAnimManager::GetAnimationBlock (406f90) between CPopulation::IsCarInCarGroup (406f50)
  and CEntity::GetIsTypeVehicle (406fa0). On main its `.pch` record was at 35572, and those two unit records at 26683
  and 27742.
- **AnimManager.h alone can't do it.** AnimManager.h right after Timer.h brings the record down to 31314, its lowest
  without moving CTimer's (24150, which has to stay between CBaseModelInfo's and CPopCycle's). Ahead of Timer.h, CTimer
  falls out instead.
- **So the unit needs more IL ahead of Entity.h.** It needs at least 3572 bytes between population.h and Entity.h,
  with no copies. That moves every later unit record by the same amount, so the `.pch` needs about as much more IL
  ahead of FileMgr.h. That keeps CFileMgr's, CStreamingInfo's, RequestAnimations' and GetLevelPlayerIsIn's records in
  their windows: the difference has to stay between -161 and +194 bytes.
- **Measured sizes.** Each candidate was measured alone with real cl 13, keyed with il-dump.
  - The unit's tail lines ahead of Entity.h: carctrl.h +4766 and pathfind.h +4752 bytes. AtomicModelInfo.h, Pad.h and
    Ped.h bring copies.
  - `.pch` headers ahead of FileMgr.h: player.h +4082, PC_PlantsMgr.h +707, shopping.h +406, record.h +418.
    entryexits.h, ColStore.h, loadingscreen.h and IplStore.h each add about 8 KB.
  - carctrl.h against player.h + PC_PlantsMgr.h (+4789) is a difference of +23.
  - pathfind.h, or pathfind.h and carctrl.h in Android's order, gives the same 2.
- **Left (2):** math.h's three and CBoundingBox::GetBoundRadius after EmptyStreamingFunction0. The unit would need 5.9
  to 8 KB of copy-free IL of its own ahead of the stub (math.h's records are at 4985-6080). It would also need its later
  copies shifted to match, and GetBoundRadius inside a 519-byte window.

## Measured

The baseline is main cba022b09. This change was measured on top of it, in the same worktree, with serial runs.

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal exe matches | the same (twice) |
| copies out of order (seq2) | 25 in 9 objects | **24** in 9 (streaming 3 -> 2) |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| LINK 7 image (`--link-only --link7`) | 1,647 bytes differ | **1,530** (-117) |
| LINK 7 `.text` in place | 0x42abd6 | 0x42ac4c; other sections 100% |
| strict | 20,123 byte-exact, 0 SUSPECT | 20,133, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- objcmp: only streaming.obj changes, in `.text` order only. Its 256 functions have the same bytes and relocations
  (fncmp). Three RenderWare objects differ only in timestamp/debug bytes.
- newsyms: 12,875 non-`.text` symbols, none moved.
- cwprobe `--full`: every joint room is main's.
- streaming's 4087e0 and 407dd0, with `--per-function`: -31..+32.
- `count-windows.py --only Renderer/streaming.cpp --shifts -32:31`: 4087e0 matches -32..+31.
- `count-windows --check` passes, and the csv is unchanged.
- `gen-ide.py --check` and `check-build-tools.py`: 0.
