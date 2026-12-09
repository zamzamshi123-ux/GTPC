# 2026-11-25: #3750 (npch) fourteen units built without the precompiled header

**Asked:** the maintainer approved (2026-11-25) one exception for #3750: the units whose function order only matches
the original's without the precompiled header are built without it. For each of pch6's 14 candidates, build it with no
`/FI` and no `/Yu` and measure its function order, its bytes, its `.bss` and the count-fragile functions; keep it only
if all of that holds. Make it a short named list in build.py, mirrored by gen-ide.py, followed by link7.py and
bss-order.py. font.cpp, TxdLoad.cpp and credits.cpp are out: their `.bss` proves `/Yu` (pchm2).

**Answer:** all 14 hold, and are `NO_PCH_UNITS` in build.py. The game's functions out of place go from 121 to 89, the
14 units' from 34 to 2, with the same bytes and the same `.bss`.

**Baseline:** 9ba3b8743, `matches`. `link7.py --compare`: 121 of 11735 functions out of place in 59 objects.

## Done

- **build.py:** `NO_PCH_UNITS`, each entry with its count and what pch5 or pch6 found holding it, and `uses_pch(source)`.
  `pch_flags` gives those files nothing, so every tool that compiles through build.py follows it: link7.py (its
  `--compare` and `--nonmatching --check` compiles), try-func.py, il-dump.py and frame-model.py. bss-order.py's own
  compile asks `uses_pch` too. The 14 units compile as they are: each includes its own headers, and none needed
  anything precompiled.h gave it.
- **gen-ide.py:** in ide/vs2002/game.vcproj each listed file has, in both configurations, `UsePrecompiledHeader="0"`
  ("Not Using Precompiled Headers") and `ForcedIncludeFiles="$(NoInherit)"`. A file's list setting adds to the
  project's unless it says `$(NoInherit)`, and VS.NET 2002's VCProjectEngine.dll has that macro (its strings, from the
  installer in deps/vsnet2002). Played as ide2's `play2002.py` does, with `$(NoInherit)` dropping the project's value,
  the 14 objects are build.py's, section for section (`.debug` aside). The NMake projects run build.py, so they follow
  it as they are. ide/README.md says so.
- **Measured, all 14 together** (each unit's own result is independent of the others: a compile is per unit):

  | unit | out of place, `/Yu` → none | `.bss` symbols (in place) |
  |-|-|-|
  | AnimBlendAssocGroup.cpp | 3 → 0 | 1 (1) |
  | AnimBlendAssociation.cpp | 4 → 0 | 1 (unmapped) |
  | AnimBlendHierarchy.cpp | 4 → 0 | 0 |
  | AnimBlendSequence.cpp | 1 → 0 | 0 |
  | RpAnimBlendClump.cpp | 1 → 0 | 1 (1) |
  | AETwinLoopSoundManager.cpp | 2 → 0 | 0 |
  | AEWaterCannonAudioEntity.cpp | 1 → 0 | 1 (1) |
  | Matrix.cpp | 9 → 2 | 0 |
  | Quaternion.cpp | 1 → 0 | 0 |
  | CarFXRenderer.cpp | 2 → 0 | 2 (2) |
  | CustomBuildingPipeline.cpp | 2 → 0 | 2 (2) |
  | PC_PlantsMgr_overlay.cpp | 2 → 0 | 2 (2) |
  | handy.cpp | 1 → 0 | 2 (2) |
  | VehicleAnimGroupData.cpp | 1 → 0 | 1 (1) |

  - *Function order:* `link7.py --compare` 121 → 89 of 11735, in 46 objects (59). COMDATs from the wrong run stay 0
    of 16173; `.text` bytes in place 80.38% → 80.70%, `.rdata` objects laid out as the original's 303 → 304 of 333.
  - *Bytes:* `try-func.py --all` 0 failed, and both exes match.
  - *`.bss`:* pchm2's `bss17.py` (each symbol's original address read back through the matched functions' DIR32s): every
    unit's `.bss` names in the same order as under `/Yu`, every placed one in place; link7.py's `.bss` 241 of 241. No
    `/Yu` gives bucket order, and with at most two symbols each these units' buckets happen to agree, so the `.bss`
    can't tell, while for font.cpp, TxdLoad.cpp and credits.cpp it does.
  - *Count windows:* `count-windows.py` (-8..+8), every count-fragile function matches at 0, with the windows they had.
    None of the fragile units is on the list, and a unit's symbol numbers are its own, so nothing moves; the 14 units'
    own numbers change (nothing precompiled ahead of them), and try-func says their functions don't care.
- **Matrix.cpp's 2:** SetRotate(const CQuaternion &) and SetUnity. pch6 put SetRotate(const CQuaternion &) in Android's
  place, after SetRotate(float, float, float), where the `.pch` held it to the original's tail; without the header
  nothing holds it, so it comes out where Android defines it, ahead of the original's place (59bbf0, after
  operator=). SetUnity goes the other way: it comes out in the unit's held tail, after operator=, where the original
  has it in place (59ae70, after operator+=), so something of the unit's own holds it (reorder.py's kind of hold), not
  the header. Both stay in Android's order.
- docs/decompiling.md (the precompiled-header section) has the exception, the rule a unit is listed by and why the
  three are not.

## Decided

- All 14 are on the list; none dropped. The list is not a mechanism: a file is added only with the same measurements
  and the maintainer's word.
- Gates on the final tree, rebased on main: `matches`, 23343eaae1b8ec10, the patched sha256, try-func 0 failed,
  `--nonmatching --link-only` built, check-relocation 0 unexplained, `link7.py --nonmatching --check` 0,
  `gen-ide.py --check`, check-build-tools, and a build from an empty object cache.

## Next

- The 89 left: ord8's census less pchm's 14. font.cpp, TxdLoad.cpp and credits.cpp (8) stay held under `/Yu`, as their
  `.bss` says they were built; what their original units had ahead of the held functions is still pch5's question.
- Matrix.cpp's two are a definition-order question now, not a precompiled one.
- Scratch: scratchpad/npch/ (percount.py from pch6, bss17.py from pchm2, play-nopch.py from ide2's play2002.py),
  backed up to ~/.cache/gtasa-maintainer/npch/.
