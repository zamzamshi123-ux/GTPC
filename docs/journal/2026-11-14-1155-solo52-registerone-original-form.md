# 2026-11-14: CSkidmarks::RegisterOne in the original's form, and two comments against the DWARF (solo52)

## Done

- **720930 `CSkidmarks::RegisterOne`** (eSkidmarkType overload): rewritten with the DWARF's locals (`C` at function
  level and again in the else block, `Test`/`BestTest`/`BestTime`, `Center`, `Radius` on its own line, `pSkidmark`
  in both blocks), `Length` reused for the second Sqrt, `float Dot`, `SideX *= (1.0f + Dot)`, `SideX *= Width` and
  `0.5f * SideX` (665:53, the `*` after the constant; Android's `SideX * 0.5f` puts it at 54), and Android's
  `SideY = -a.x + b.x` (633's columns). It matches with no FAKEMATCH: #1803's whiles are the original's, as both
  searches have the test in the condition (symptom 2026-11-14-1155). line-diff.py: from 31 real hunks to none; what's
  left is spacing, aligned `=`s, the bound's 16-character name, the PC-only replay check and Vector.h's header rows.
- The length tests are `<=` with the 1.0f arm first: the PC code's `test ah, 41h; jp` is `<=` (`!(Length > 0.0f)`
  gives `je`, `Length > 0.0f` the arms the other way round), and the original's divides are six lines below each `if`
  (636/642, 648/654), which is the `if { X = 1.0f; } else {` layout. libGTASA's `ble` is r15c's `!(Length > 0.0f)`,
  not `<=` (`bls`): the two exes differ only for a NaN.
- `BestTest >= 0` stays: Android's `> -1` is 148 bytes off on cl 13.
- **roadblocks.cpp** (`GenerateRoadBlocks` draft, 4629e0): the DWARF has `Center` at 307 (no location), assigned on
  308 (Coors2 at :92), and `Distance = (Center - FindPlayerCoors(-1)).Magnitude()` on 310 (FindPlayerCoors at :24). In
  that form cl 13 is unchanged (1127 bytes) and VC10 against Steam goes from 1233 to 1224 bytes.
- **Heli.cpp** (`CHeli::GenerateHeli`, 6c6520): Android's `Coors.z = CMaths::Max(...)` (1577:33 and :79) and
  `SetTranslate(Coors)` (1579) still match; line-diff.py has no hunk of ours left.

## Next

#1803's other spots (osw.cpp, replay.cpp, diPadInit) have no Android source; the columns rule above may still say for
QuadTree-like functions elsewhere whether a loop's test is in its condition.
