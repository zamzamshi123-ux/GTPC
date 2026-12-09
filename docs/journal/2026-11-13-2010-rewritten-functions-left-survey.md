# 2026-11-13: solo3, the rewritten functions nobody has finished

**Done**
- Counted config/rewritten.csv (1,207 rows) against config/matched: 648 patched and 296 moved match, 179 moved are dual,
  11 patched and 8 moved are equivalent. Left: 39 `patched` drafts, 9 `patched` with no row, 5 `moved` drafts and 12
  `moved` with no row.
- Measured the 25 patched drafts outside zyqvolt's files (Audio, script*.cpp) and zsrv's and SalihOPP's held ones
  (Collision.cpp, Automobile.cpp, Vehicle.cpp, carai.cpp, Camera.cpp's CamControl), with `try-func.py --flags
  /DNONMATCHING` and the masked sequence diff. **None differs only in its replaced ranges**: in every one cl's bytes
  differ somewhere SecuROM didn't touch, so `--equivalent` can't take any of them yet.

  | Draft | Normalised instructions off (ours / original) | Where |
  |---|---|---|
  | 612f90 `ChooseCivilianOccupation` | 6 / 8 | the end's sete/lea against two returns (VC10 does the same) |
  | 5f5a30 `GetIsLineOfSightClear` | 10 / 10 | dot products' operand order |
  | 557530 `CRope::Update` | 16 / 12, 58 bytes | two operand orders, a lea |
  | 4cc970 `_rxD3D9VideoMemoryRasterListRestore` | 17 / 15 | the palette test in memory (below) |
  | 587000 `CRadar::DrawEntityBlip` | 15 bytes | one scheduling region (runway lights) |
  | 68dc60 `CTaskComplexKillCriminal::CreateFirstSubTask` | 21 / 21 | a dead store of the model index |
  | 4619c0 `CreateRoadBlockBetween2Points` | 20 / 20 | `+= GetTranslate()` operand orders |
  | 436540 `UpdateCarOnRails` | 25 / 24 | the wobble sums merged |
  | 6c94a0 `CPlane::PreRender` | 27 / 34 | skirt blends, hydraulics load order |
  | 5d13e0 `GenericSave` | 61 / 43 | one tail merge |
  | 4c4570 `SetupVehicleUpgradeFlags` | 59 / 60 | the first NULL test folded (below) |
  | 4629e0, 52fe10, 56f8d0, 5f1fa0, 604500, 63e990, 6513a0, 68e950, 72cae0, 73b550 | 71 to 195 | |
  | 430050, 457410, 45f380, 614720 | 249 to 595 | |

  Every one of them already carries notes from several passes today; the differences were understood and I found no
  natural form, so I stopped after two.
- 4cc970: tried against the SDK object (`rwcore.lib`'s d3d9raster.obj, which has the original's `xor eax, eax; mov ah,
  [esi + 23h]; test ah, 60h`). Note added to its comment. Still a draft.
- 4c4570: worked out why `this` and pName are only on the stack in the original (the two literal addresses take the
  registers for the unfolded NULL tests), and tried seven loop and table forms in a scratch file. Note added. Still a
  draft.
- The 9 `patched` with no row are all libjpeg's (`Libraries/libjpeg`: emit_bits, emit_marker, jinit_marker_writer,
  jpeg_add_quant_table, jinit_color_deconverter, get_sof, next_marker, alloc_small, default_decompress_parms). Android's
  `Code/jpeg` only has the game's wrapper, not libjpeg itself, and there is no `src/Libraries`. Not started.
- The 12 `moved` with no row: 10 are `Libraries/HASP` (MD5Init/Update/Final/Transform and six sub_ functions near
  them), which Android doesn't have either. `dummy_421120` is `CVehicleModelInfo::IncreaseNumTimesUsed` (its alias is
  already in config/aliases), an inline whose only caller is the GenerateOneRandomCar draft, so the matching build
  can't emit it; its Steam pair (422310) is only `likely`. `sub_492cb0` is in script8.cpp (zyqvolt's). Not started.
- The 5 `moved` drafts: four are in script5.cpp and script11.cpp (zyqvolt's). `CPlayerPedData::operator=` (45c4b0) is
  the function HOODLUM nopped a SecuROM check in, and its Steam pair (460b10) is only `likely`, so it can't be dual.
  Not started.

**Learned**
- cl 13 folds the NULL test of a local table's first entry into nothing whatever the table holds (literals, `extern
  const char[]`, built by a constructor) and whatever the loop form, unless the loop has a bound. VC6 does the same with
  a format test passed through an inlined static helper. Both are written in the drafts' comments.

**Next**
- Nothing in this set is one step from `--equivalent`. The libjpeg and HASP rows need a decision on whether
  `Libraries/` code gets a source tree at all, and where it may come from, as Android has none of it.
