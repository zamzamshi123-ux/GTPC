# 2026-12-01: Renderer.h and CutsceneMgr.h out of streaming.cpp's precompiled header (#4475)

**Done:** streaming.obj's CRenderer copies (IsLoadingPriority, SetIsLoadingPriority, GetLowLodDistanceScale,
407360-407380) and CCutsceneMgr::IsCutsceneProcessing (407390) are in place, after EmptyStreamingFunction3 (407350) and
ahead of CVehicleModelInfo's (4073a0), as the original's head run has them. Before, precompiled, they came out after
ClumpModelInfo.h's copies.

- `src/Game/precompiled_streaming.h` (the tenth precompiled header, streaming.cpp's alone) no longer holds Renderer.h
  and CutsceneMgr.h. The other 24 headers and their order are lc3's.
- streaming.cpp includes both right after EmptyStreamingFunction3: copies-only lines, placed by the original's copy
  run (12:43Z ruling, untagged). Their old lines in the list of headers with no copy in the run go, as they'd be
  repeats.
- tools/build.py: STREAMING_PCH_UNITS' comment has the new numbers. gen-ide.py and ide/ need no change
  (`gen-ide.py --check` passes).

The lever is the `.pch` list: a precompiled inline's copy comes out where the unit's own IL passes its offset in the
`.pch` (docs/symptoms/2026-11-25-1428-*), and lc3's search found no place in the list that put these four between
EmptyStreamingFunction3 and VehicleModelInfo.h's. Parsed by the unit itself, cl writes them where the include line is.
cen12 found it with one-unit compiles (#4475 7291920083); this lands it on main 679c12c5f:

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 43 in 17 objects | **39** in 17 (streaming 10 -> 6) |
| adjacent original pairs (pairreg) | | 1 fixed, 0 reversed |
| own functions out of place | 0 of 473 | 0 of 473 |
| LINK 7 `.text` in place | 0x42a620 | 0x42a700 |
| LINK 7 image (`--link-only --link7`) | 4,153 bytes differ | **3,849** (-304) |
| SecuROM slots the pass can't rewrite | 6 | 5 (4072e0 now rewritten; 407dd0 still refused) |
| strict | 19,959 exact, 0 SUSPECT | 19,985 exact, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |
| non-`.text` symbols (mapgrep) | 12,875 | 12,875, none moved |

`try-func --all`: 0 failed. `--nonmatching` builds. check-relocation and data-coverage are as main's. objcmp: only
streaming.obj differs in its sections, in `.text` order; its 262 functions' bytes (fncmp, labels normalised) are the
same. `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes. crX's cwprobe `--full`: all -9..+14 at
shift 0, every map and joint room as main's. streaming's own probe (`--only streaming --add 4087e0,407dd0 --per-function
--full`) and `count-windows.py --only Renderer/streaming.cpp --shifts -32:31`: 4087e0 and 407dd0 match at all 64 shifts,
as on main.

**Learned (cen12's one-unit compiles):** Renderer.h alone out of the header gives streaming 5 out of order of main's 8
at the time, CutsceneMgr.h alone 7, both 4. Taking AnimManager.h out as well (for GetAnimationBlock, 406f90) gives 14.

**Next:** streaming's 6 left: math.h's three and GetBoundRadius after the head stub, GetAnimationBlock and
GetLevelPlayerIsIn (PopCycle.h includes zones.h) (lc3's and cen12's bounds, #4475).
