# 2026-12-01: Building.cpp on a precompiled header of its own, with Placeable.h and Pools.h (copies 31 -> 30) (#4475)

**Done:** Building.obj had one copy out of order: CPools::GetBuildingPool (403df0) came ahead of LOCALE.H's ___dummy
(403de0), which the unit's `<ios>` brings (see Building.cpp's comment). The census had this row as "a .pch-list change only".

A precompiled inline's copy comes out where the unit's own IL passes the inline's offset in the `.pch`
(docs/symptoms/2026-11-25-1428-*). Read by the unit, Pools.h (line 2) puts GetBuildingPool at U 33863, ahead of ___dummy
(U 60136, after `<ios>`'s IL).

Precompiled after the main list, Pools.h moves GetBuildingPool to P 53284, but that is still short of ___dummy (U 58325
then). Placeable.h ahead of Pools.h closes the gap from both sides:
- the unit no longer reads Placeable.h (it came through Building.h -> Entity.h), so ___dummy is lower;
- GetBuildingPool's offset is higher.

- `src/Game/precompiled_building.h` is a precompiled header used by Building.cpp alone (build.BUILDING_PCH_UNITS, under
  the user's 2026-12-01 go-ahead for measured `.pch`-list changes). It holds precompiled.h's 23 headers, then Placeable.h
  and Pools.h. The unit text doesn't change.
- Building.obj has no copy of Placeable.h's inlines, and its `_$E` initialisers (Camera.h's and handlingMgr.h's) stay,
  because those headers stay with the unit.
- tools/gen-ide.py has the header's through name and unit, and ide/ is regenerated.

The order came from a search (one-unit compiles), not from a known original list. Every existing header with Pools.h last
gives 1. With Placeable.h and ColModel.h ahead of Pools.h: 0 as well.

Measured on main f054bbb9c (with #4747):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 31 in 12 objects | **30** in 11 |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| `.text` in place (LINK 7) | 0x42a95d | 0x42a95d |
| objects at the original's address | 871/883 | 872/883 |
| LINK 7 image (`--link-only --link7`) | 3,062 bytes differ | **3,056** (-6) |
| strict | 20,035 exact, 0 SUSPECT | 20,037 exact, 0 SUSPECT |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump); objcmp: only Building.obj's function order differs (all 31 functions and every other section byte-identical); cwprobe --full all -9..+14 at 0, every room as main's; `count-windows.py --shifts -2:2 --check` passes (Building.cpp hosts no count-fragile function); `gen-ide.py --check` passes.

(main's numbers are the gate run of #4747's branch, whose tree is f054bbb9c's.)
