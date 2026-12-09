# 2026-12-01: #4475 (cen13) streaming's GetLevelPlayerIsIn: zones.h precompiled, CutsceneObject.h and Object.h after it

**Done:** one more of streaming.obj's head-run copies is in place, with the same bytes and `.bss`.

- `src/Game/precompiled_streaming.h` gains zones.h, right after Streaming.h. streaming.cpp is the list's only unit.
- streaming.cpp's existing CutsceneObject.h and Object.h lines move up, to right after zones.h's line. zones.h's line
  is now a repeat. Android's streaming.cpp has the same relative order: zones.h, Radar.h, CutsceneObject.h, Object.h,
  ..., General.h.
- tools/build.py: only the STREAMING_PCH_UNITS comment changes. Its "with zones.h" (and gen-ide.py's) are now true again.

## Learned

- **The original's run.** It has CTheZones::GetLevelPlayerIsIn (407150) between EmptyStreamingFunction1 (407140) and
  CGeneral::GetRandomNumber16 (407160).
- **Why main had it wrong.** On main, zones.h is parsed by the unit through PopCycle.h (line 33, as Android's PopCycle.h
  includes it), so the copy came at the head of the run (cen12).
- **Precompiled, zones.h alone isn't enough.** Right after Streaming.h, its GetLevelPlayerIsIn record sits at .pch
  offset 40263. EmptyStreamingFunction1 is at unit offset 39503 and GetRandomNumber16 at 39797, so the copy came after
  CGeneral's. The unit needs more than 466 bytes of its own IL between the stub and General.h, from lines that bring
  no copies. Nothing after General.h in the run is precompiled, so that IL moves no other copy.
- **Which lines.** Each of the unit's tail include lines was tried there alone, as one-unit compiles with real cl 13.
  - 3 out: Building.h, carctrl.h, pathfind.h, Pad.h, AtomicModelInfo.h, CutsceneObject.h, Object.h.
  - Every other line gives 4 or more.
  - CutsceneObject.h and Object.h are the ones that sit between zones.h and General.h in Android's file.
- **zones.h anywhere else in the list** puts the record at 36256 (ahead of Streaming.h) or 51252 (at the end). Neither
  falls in the window.
- **Left (3):**
  - math.h's three and GetBoundRadius after EmptyStreamingFunction0: the unit would need 5.9-8 KB of copy-free IL of
    its own ahead of the stub. math.h's records start at .pch offset 1204, and fabsf/floorf/sqrtf are at 4985-6080.
  - GetAnimationBlock (.pch 35572, wanted between unit 26812 and 27871).
  - A first-improvement climb over the list (about 500 moves, adds and drops of the unit's tail headers) found nothing
    better than these.

## Measured

The baseline is main 5b748fe33. This change was measured on top of it, in the same worktree, with serial runs.

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal exe matches | the same (twice) |
| copies out of order (seq2) | 30 in 11 objects | **29** in 11 (streaming 6 -> 5) |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| LINK 7 image (`--link-only --link7`) | 2,838 bytes differ | **2,356** (-482) |
| LINK 7 `.text` in place | 0x42a9d3 | 0x42ab0b; other sections 100% |
| strict | 20,079 byte-exact, 0 SUSPECT | 20,096, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- objcmp: only streaming.obj changes, in `.text` order only. Its 256 functions have the same bytes and relocations
  (fncmp). Three RenderWare objects differ only in timestamp/debug bytes.
- newsyms: 12,875 non-`.text` symbols, none moved.
- cwprobe `--full`: every joint room is main's (all -9..+14).
- streaming's 4087e0 and 407dd0, with `cwprobe --full --per-function`: -31..+32, as on main.
- `count-windows.py --only Renderer/streaming.cpp --shifts -32:31`: 4087e0 matches -32..+31.
- `count-windows --check` passes, and the csv is unchanged.
- `gen-ide.py --check` and `check-build-tools.py`: 0.
