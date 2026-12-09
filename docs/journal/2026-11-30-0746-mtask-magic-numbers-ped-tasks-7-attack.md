# 2026-11-30: (mtask) magic numbers: the ped tasks, part 7: TaskAttack (#4501, part of #4452)

## Done

- `TaskAttack.h`: 181 defines in one block after the forward declarations, grouped by class (fighting,
  melee combos with `MELEE_NUM_ATTACKS` for tMeleeComboSet's seven arrays, use gun, gun control, drive-bys, kill ped
  on foot, stealth kill, ...); 311 sites.
- Existing names: Events.h's `E_PRIORITY_*` for the event priority compares (22, 31, 57, 60, 62).
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- `USE_GUN_RIGHT_ARM`/`LEFT_ARM` (0, 1) are g_ikChainMan's arm ids.
- Left: blend deltas and the IK calls' blend arguments; values already in globals, statics and local consts; PI
  fractions; `* 1000.0f` and `/ 50.0f` conversions; sentinels; the hit and drive-by sides 0..3 (no enum, and the
  drive-by ones are in FAKEMATCH #2686's block); `SetCurrentWeapon(0)` (overloaded).
- For other headers: the `13` weapon slots (Ped.h) and `IsWeaponFlagSet(0x40000)` (a `WEAPONINFO_` flag,
  WeaponInfo.h).
