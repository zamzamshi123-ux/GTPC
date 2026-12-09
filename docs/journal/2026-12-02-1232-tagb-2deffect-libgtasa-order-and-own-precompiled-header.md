# 2026-12-02: #4399 (tagB) 2dEffect.cpp in libGTASA's order on a precompiled header of its own, CEffectUserList() back in class

**Done:** FAKEMATCH #4399 is gone. `CEffectUserList() { Flush(); }` is back in the class, as libGTASA's DWARF and
Android's 2DEffect.h have it, and its out-of-class `inline` definition in 2dEffect.cpp is removed. 2dEffect.obj keeps
the same bytes, the same order and the same `.bss`. The cause is `hold2`'s (#4399, 2026-11-30); this lands it under the
user's 2026-12-01 decision that lets zsrv's agents open measured `.pch`-list changes.

- 2dEffect.cpp's functions are in libGTASA's definition order, which is also Android's 2dEffect.cpp's:
  - Init, CScriptedEffectPair(), ~CScriptedEffectPair, CScriptedEffectPair::Flush;
  - CScriptedEffectPairs(), ~CScriptedEffectPairs, AddScripted2DEffect, ReturnScripted2DEffect,
    CScriptedEffectPairs::Flush, AddPair, GetEffectPairs, GetIndex;
  - the plugin's constructor, destructor, copy and stream callbacks, then PluginAttach and the Roadsign ones.

  The bodies are unchanged.
- `src/Game/precompiled_2deffect.h` holds precompiled.h's headers, then handy.h. 2dEffect.cpp is its only unit.
- It's wired as #4782's header is:
  - in tools/build.py, `EFFECT2D_PCH_HEADER`/`EFFECT2D_PCH_UNITS` and `second_pch_header`;
  - in tools/gen-ide.py, `EFFECT2D_PCH_THROUGH`/`EFFECT2D_PCH_UNIT` (`gtasa_2deffect.pch`);
  - ide/ is regenerated.

## Learned

- **The original's 2dEffect.obj is pass 1 plus one round** (`hold2`). Round 2 is, in key order: CEffectUserList()
  (6fa6d0), Init, CScriptedEffectPair(), CScriptedEffectPairs(), AddScripted2DEffect, GetEffectPairs,
  RpGeometry2dEffectDestructor (6fa880) and PluginAttach (6fa970). Everything else is pass 1, in definition order.
- **Under libGTASA's order, that's exactly the set that waits.**
  - Init and the two constructors inline the Flush bodies defined after them, and so does AddScripted2DEffect.
    GetEffectPairs inlines GetIndex, which comes after it.
  - The in-class CEffectUserList() inlines Flush, which is declared after it in the class and defined after the class.
    An in-class body that inlines a later member waits too (real cl 13 boxes, `hold2`'s c1-c3 against c1b-c3b). Since
    every later function also waits, it comes first in round 2, ahead of Init: 6fa6d0.
  - Ours had been in emission order, so nothing else waited and the in-class constructor came out alone at the end.
    That's why #4406 moved its definition into the .cpp.
- **handy.h has to be precompiled for the last two.** With the unit reading handy.h itself (through 2DEffect.h),
  RpGeometry2dEffectDestructor and PluginAttach stay in pass 1, so they're 2 own functions out. With handy.h
  precompiled, C2dEffect::Shutdown's DESTROYATOMIC is a precompiled inline, so the destructor waits on it. PluginAttach
  names the destructor, so it waits too. Both then come at the end, as the original's.
- **Only in a per-unit header.** handy.h added to precompiled.h itself moves Stats.cpp's 55a780 (3 bytes) and
  PedGroup.cpp's 5f8180 (9 bytes) (`hold2`).

## Measured

The baseline is main 86f655aaa. This change was measured on top of it, in the same worktree, with serial runs.

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal exe matches | the same (twice) |
| own functions out of place | 0 of 473 | 0 of 473 |
| copies out of order (seq2) | 7 in 3 objects | 7 in 3 objects |
| LINK 7 `.text` in place | 0x42af41 | 0x42af41; other sections 100% |
| LINK 7 image (`--link-only --link7`) | 206 bytes differ | 206 |
| strict | 20,215 byte-exact, 0 SUSPECT | 20,215, 0 SUSPECT |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: as main's. data-coverage: 0x0 of 0xc3. newsyms: 12,875 non-`.text` symbols, none moved.
  pairreg: fixed 0, regressed 0.
- fncmp (cl's numbered labels normalised): 2dEffect.obj's 32 `.text` COMDATs have the same bytes and relocations.
  objcmp lists 43 objects. Apart from three RenderWare objects (timestamp/debug bytes only), they're the units that read
  2DEffect.h or handy.h, and only cl's numbered labels differ (`$T`, and Events.obj's `$Melee$`/`$Gun$`).
- bssdump: 0 of 1,036 objects differ.
- cwprobe `--full`: all -9..+14. Every joint room is main's except Init_overlay's, which goes from -30..+32 to
  -31..+30: LoadHandlingData (5bd830) has its one far hole 2 shifts lower, because Init_overlay.cpp reads 2DEffect.h and
  its in-class constructor body.
- `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes (5bd830 still -2 +2), and the csv is
  unchanged.
- `gen-ide.py --check`: exit 0.

## Next

- `tagA` (#4397/#4373) is putting a body back in handy.h and adding a handy.h `.pch` for handy.cpp and Timer.cpp. That
  touches precompiled_2deffect.h's last header, so whichever of the two lands second re-gates 2dEffect.obj and
  Init_overlay's room on the merged tree.
