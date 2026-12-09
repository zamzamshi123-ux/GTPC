# 2026-11-29: #3751 (cpo9) census at 142 copies and 13,236 bytes, and two FAKEMATCH-fitting packages

**Asked (maintainer):** for #4308 (plain `build.py` with LINK 7.0 ends in `matches`):
1. a census of current main by object, with each object's LINK 7 image bytes, its cause where known and its status (owned, in-flight PR, or open);
2. every open object split into two disjoint packages of roughly equal bytes for FAKEMATCH fitting, under the user's standing approvals (tagged forms that place copies, `.pch`-list changes measured better, tagged invented count payments when no backed ones are left).

The work was read-only; nothing in src/ changed. On #3751:
- the census: [7263331102](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7263331102);
- the packages: [7263331437](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7263331437).

## Done

### Numbers (main 4f1902a2c, #4406)

| | 885bdceef (cpo8) | 4f1902a2c |
|-|-|-|
| build, ld relink | `matches` | `matches` |
| own functions out of place | 0 | 0 of 11,749 |
| copies out of order (seq2) | 173 in 53 objects | **142** in 42 |
| LINK 7 image, compact / patched | 23,258 / 21,835 | **14,667 / 13,236** |
| `.text` in place | 99.59% | **99.77%**, 841 of 883 objects |
| other sections | 100% | 100% |

Of the 13,236 patched bytes, 11,830 are in the 42 objects with copies and 1,406 in neighbours with no copy of their own (AEGlobalWeaponAudioEntity 333, Vector 208, TaskCar 196, Physical 195, PedIntelligence 111, ...), which move with their runs.

### By status

| status | copies | bytes |
|-|-|-|
| in flight, #4409 (cwe): EventHandler, replay, Ped, Stats | 9 | 862 |
| in flight, #4410 (inv): Vehicle | 1 | 36 |
| in flight, draft #4411 (pcl): IplStore under a 5th `.pch` | 2 | 2,074 |
| open, package A: script, streaming, script10, Events, script12, pickups, entryexits, gamelogic, shopping, script11, script7, World, script6 | 74 | 4,459 |
| open, package B: QuadTree, Camera, TaskGoTo, AnimManager, AEDataStream, Entity, Frontend, Collision, ColStore, TaskAttack, pathfind, weather, AEUserRadioTrackManager, MemoryMgr, Heli, phones, specialfx, MBR_CustomBuildingDNPipeline, Radar, PostEffects, carai, taskallocator, Building | 56 | 4,399 |
| neighbours | 0 | 1,406 |
| **total** | **142** | **13,236** |

pcl released the pchz, Rect.h and QuadTree rows at 21:53Z (no `.pch`-list form reaches them), so they're in the packages as unit-side fits.

By cause (cen.py): pch/x-hdr 55, own/x-hdr 35, stub 26, pch/x-own 9, own/same-hdr 4, held 4, own/x-own 3, tpl/x-hdr 3, the rest 4.

### The packages

Each package is a table of its objects, with their rows (address, what, cause), the count-fragile functions in each unit and the known leads. Files are disjoint from each other and from #4409, #4410 and #4411. The rules:
- forms go in the package's `.cpp` files only, with no shared-header edits unless they're named on #3751 first;
- a cleanup issue per form;
- measure seq2, the image, own, bytes, `.bss` and `count-windows.py --shifts -2:2` per object.

Package B also takes #4409's leftover rows (EventHandler's ClearTaskEventResponse, replay 4, Ped 1, Stats 1) once it merges.

## Method

cpo7/cpo8's kit, backed up in `~/.cache/gtasa-maintainer/cpo9/`:
1. `build.py`, then seq2 and cen.py on the build;
2. `build.py --link-only --link7`, keeping LINK's postlinked exe and map;
3. the ld relink, then imgattr2 with `REF=build/gta_sa.exe`, the real patched exe (sha256 equals config/gta_sa_patched.sha256), against the LINK exe;
4. mkbyobj.

**Pitfall:** imgattr2's reference has to be build/gta_sa.exe after the relink. Copied straight after the `--link7` step, it's LINK's own output, and only 1,568 bytes show.
