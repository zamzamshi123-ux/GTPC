# 2026-12-01: TaskAttack.cpp on a precompiled header of its own, with ColModel.h, Placeable.h and <vector> (copies 32 -> 31) (#4475)

**Done:** TaskAttack.obj had one copy out of order, CBoundingBox::SetBoundOffset. The original has it at 61c1a0, between
CWeaponInfo::GetReloadAnim (61c180) and CTaskSimpleFight::GetAttackRange (61c1c0), which are WeaponInfo.h's and TaskAttack.h's
copies. Ours came out with ColModel.h's other copies, where the unit reads ColModel.h (PedGroup.h -> PedAttractor.h ->
Entity.h), long before WeaponInfo.h (`rw2`, #4475 7291252282: "a precompiled ColModel.h in that window").

A precompiled inline's copy comes out where the unit's own IL passes the inline's offset in the `.pch`
(docs/symptoms/2026-11-25-1428-*). So ColModel.h has to be precompiled at an offset between the unit's GetReloadAnim and
GetAttackRange. Moving a header the unit reads ahead of WeaponInfo.h into the `.pch` does two things: it lowers the unit's
offsets by that header's IL, and, if it comes ahead of ColModel.h in the list, it raises ColModel.h's offset by the same
amount.

- `src/Game/precompiled_taskattack.h` is a precompiled header used by TaskAttack.cpp alone (build.TASKATTACK_PCH_UNITS,
  under the user's 2026-12-01 go-ahead for measured `.pch`-list changes). It holds precompiled.h's 23 headers, then
  ColModel.h, Placeable.h and `<vector>`. The unit text doesn't change.
- With this header, SetBoundOffset is at `.pch` offset 53402. GetReloadAnim is at unit offset 51866 (99794 before) and
  GetAttackRange at 57488 (105416 before).
- None of ColModel.h's, Placeable.h's or `<vector>`'s other copies in TaskAttack.obj is one the original keeps (LINK takes
  them from other objects), so moving them changes no other row.
- tools/gen-ide.py has the header's through name and unit, and ide/ is regenerated.

The order came from a search (one-unit compiles, below), not from a known original list.
- With ColModel.h alone after the list: 53.4K, against a window of 95.7K-101.3K.
- With Placeable.h ahead of ColModel.h: 60.3K, with the window at 51.9K-57.5K.
- With `<vector>` ahead of ColModel.h: own functions go out (32).
- ColModel.h, Placeable.h, `<vector>`, or ColModel.h, `<vector>`, Placeable.h: 0.

Measured on main 295622c10:

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 32 in 13 objects | **31** in 12 |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| `.text` in place (LINK 7) | 0x42a8f3 | 0x42a95d |
| objects at the original's address | 870/883 | 871/883 |
| LINK 7 image (`--link-only --link7`) | 3,201 bytes differ | **3,062** (-139) |
| strict | 20,027 exact, 0 SUSPECT | 20,035 exact, 0 SUSPECT |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump); objcmp: only TaskAttack.obj's sections differ, in order and in cl's numbered `$L`/`$T` EH labels (with those normalised, all 577 functions and every other section are byte-identical); cwprobe --full all -9..+14 at 0, every room as main's; `count-windows.py --shifts -2:2 --check` passes (TaskAttack.cpp hosts no function of config/count-windows.csv; cwprobe's TaskAttack room is main's); `gen-ide.py --check` passes.
