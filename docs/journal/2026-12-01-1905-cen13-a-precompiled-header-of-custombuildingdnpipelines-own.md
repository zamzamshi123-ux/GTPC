# 2026-12-01: #4475 (cen13) a precompiled header of CustomBuildingDNPipeline.cpp's own

**Done:** CustomBuildingDNPipeline.obj's last two copies out of order are now in place, with the same bytes and `.bss`.
This lands under the user's 2026-12-01 decision that lets zsrv's agents open measured `.pch`-list changes.

- `src/Game/precompiled_pipes.h` holds precompiled.h's 23 headers with one more: CustomPipelinesCommon.h, right
  before CustomCarEnvMapPipeline.h. CustomBuildingDNPipeline.cpp is its only unit, and nothing in that file changes.
- It's wired as #4738's header is:
  - in tools/build.py, `PIPES_PCH_HEADER`/`PIPES_PCH_UNITS` and `second_pch_header`;
  - in tools/gen-ide.py, `PIPES_PCH_THROUGH`/`PIPES_PCH_UNIT` (`gtasa_pipes.pch`);
  - ide/ is regenerated.

## Learned

- **The original's run.** The original's run at 5d5df0 goes:
  1. CompressedFloat.h's CompressTranslationFloat8 and DecompressTranslationFloat8 (5d5df0, 5d5e00);
  2. CustomPipelinesCommon.h's CBMATFX_GET_PASS_CFG and CBMATFX_SET_PASS_CFG (5d5e20, 5d5e30);
  3. CustomCarEnvMapPipeline.h's CustomEnvMapPipeMaterialData accessors (5d5e40-5d5f60);
  4. the unit's own functions, from 5d5f80.
- **Why main had it wrong.** On main, CustomPipelinesCommon.h is the one header of the three that the unit parses
  itself. Its records' unit offsets are small, so its two copies came first, ahead of the precompiled CompressedFloat.h
  ones. A precompiled inline's copy comes out where the unit's own IL passes its `.pch` offset
  (docs/symptoms/2026-11-25-1428-*).
  - Moving the unit's include line can't fix that. `rw3` tried every later slot (lines 4-23) and always got 2 out.
- **The fix.** Precompiled right before CustomCarEnvMapPipeline.h, CBMATFX_*'s records sit between CompressedFloat.h's
  (which precompiled.h reaches earlier, through AnimManager.h's AnimBlendKeyFrame.h) and CustomCarEnvMapPipeline.h's.
  That's the original's order. The header first, or with CompressedFloat.h named ahead of it, gives the same 0.
- **Why a header of its own.** Only CustomBuildingDNPipeline.cpp gains from this. Every other unit keeps its header.

## Measured

The baseline is main 295622c10. This change was measured on top of it, in the same worktree, with serial runs.

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal exe matches | the same (twice) |
| copies out of order (seq2) | 32 in 13 objects | **30** in 12 objects |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| LINK 7 image (`--link-only --link7`) | 3,201 bytes differ | **3,131** (-70) |
| LINK 7 `.text` in place | 0x42a8f3 (99.96%) | 0x42a92a; other sections 100% |
| objects at the original's address | 870 of 883 | 871 |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- strict: 20,031 byte-exact, 0 SUSPECT.
- objcmp: only CustomBuildingDNPipeline.obj changes, in `.text` order only. Its 51 functions have the same bytes and
  relocations (fncmp). Three RenderWare objects differ only in timestamp/debug bytes.
- newsyms: 12,875 non-`.text` symbols, none moved.
- cwprobe `--full`: all -9..+14, with every other object byte-identical. The unit hosts no count-fragile function.
- `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes, and the csv is unchanged.
- `gen-ide.py --check`: exit 0.
