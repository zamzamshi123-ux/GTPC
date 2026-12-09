# FAKEMATCH cleanups, second batch

## Done

- #899: `numRequests = MAX(10, 2 * ms_numModelsRequested);`. Android's operand order, `MAX(2 * n, 10)`, is 9 bytes off.
- #964, #903, #627, and IsInTunnel of #851: a byte-sized flag result (`shr al, 4 / and al, 1`, `mov al, [flags] / and al, 1`,
  `test al, al / setne al`) comes from an `if (x & bit) return true; return false;` (or the matching `if`/`else`
  assignment), with no casts. In isCurrentModeFullscreen, which returns RwUInt8, `return (flags & bit) != 0;` matches too.
  The other twelve CCullZones getters, whose flags aren't in the low byte, match in the same form, so they're all
  written that way now.
- #657: Android has the two strength locals the tag said it didn't. It matches with PlayerStrength declared first and
  `PlayerStrength >= TotalEnemyStrength`.
- #879: test `m_nNoOfTriangles` itself before copying it into the int32.

## Left

- #851's `^` (`==` forms are 1 or 2 bytes off), #616, #871, #917, #942, #814, #884, #738, #878: tried and commented on.
