# 2026-11-16: gpd, #2193's getter sites against libGTASA's inlined entries

**Done:** mapped every player-data, lock-on and intelligence read in the two #2193 functions to libGTASA's inlined
getter entries (`tools/locals.py`, by call line).

- `CTaskSimpleSwim::ProcessControlInput` (688a90): GetPlayerData entries at 1938, 1954, 2060, 2124, 2166, 2173 and
  2202 are the early return, the dive arm, the underwater sprint test, the two acceleration-limit compares, the
  fall-off test and the final `> 0.5f` test; the other seven reads have no entry (their loads are CSE'd). With our
  `/= 128.0f`, the DWARF's getters at sites 1-3 are 12 bytes off, and only no getter ahead of the 2-player dot product
  is exact. libGTASA's inlined `operator/` at 1944, the declaration line, is Android's `CVector2D(...) / 128.0f`; with
  it, Android's getters everywhere are exact. The direct reads, the CPed friend line and the #2193 tag are gone.
- `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530): each of the six remaining direct reads has a getter entry
  (GetPedIntelligence at 1022 and 1219, GetWeaponLockOnTarget at 1072, 1093, 1118 and 1203), so the original called
  the getters there too. No mask is exact: a getter at either of the first two is 1100+ bytes off, and any getter
  among the other four is 6 bytes off. Android's ternary steps, its LimitRadianAngle argument, MIN and the idle test's
  order don't help (MIN with all reads direct is 2 bytes off). The tag stays; the function's comment has the mapping.

**Learned:**

- A missing inlined entry is no evidence either way, but an inlined operator on a declaration line pins how the
  declaration was written, and that can be the count a getter tag stood in for.
- Table: `/home/owner/.cache/gtasa-pc/nearmiss/gpd.txt`.
