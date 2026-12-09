# 2026-12-01: Collision.cpp on a precompiled header of its own, Draw.h and Timer.h ahead of the maths headers (copies 32 -> 31) (#4475)

**Done:** Collision.obj had one copy out of order, CColLine() (4119c0). The original has it between CMaths::Sqr (4119b0)
and CVector's operator/ (4119d0), and it has CMatrix's operator*= (411a80) ahead of CCollisionData's accessors (411af0).

The mechanism is from `rw2` (#4475 7291252282). A precompiled inline's copy comes out where the unit's own IL passes the
inline's offset in the `.pch` (docs/symptoms/2026-11-25-1428-*). CColLine() calls CVector() (precompiled), so it is held
until the unit passes CVector()'s offset (pch5). Under the maths header, the unit reads ColLine.h at offset 18418, but it
has to be between CVector() (9620) and operator/ (13190). `rw2` found that this "needs 5.2-8.8 KB less unit IL ahead of
ColLine.h with Placeable.h still ahead". The unit's IL ahead of ColLine.h is Camera.h's own, Placeable.h, Draw.h, Timer.h
and `<new>`. Camera.h has to stay with the unit, because its constants' dynamic initialisers are in every reader.
Placeable.h has to stay too, for CPlaceable::GetMatrix (411990), which comes ahead of Sqr.

Moving only Draw.h, Timer.h and `<new>` after the maths headers lowers CColLine() by 4.4 KB. That isn't enough, and taking
more out of the unit sends CMatrix's copies after ColModel.h's (operator*= has to stay ahead of GetNoOfSpheres). Putting
Draw.h and Timer.h ahead of Maths.h in the list instead raises the maths headers' offsets as well. Vector2D.h after
matrix.h brings CMatrix's copies back ahead of ColModel.h's.

- `src/Game/precompiled_collision.h` is a precompiled header used by Collision.cpp alone (build.COLLISION_PCH_UNITS, moved
  from MATHS_PCH_UNITS, under the user's 2026-12-01 go-ahead for measured `.pch`-list changes). It holds Draw.h, Timer.h,
  Maths.h, Vector.h, matrix.h, Vector2D.h and `<new>`. The unit text doesn't change.
- With this header:
  - Sqr is at P 9869, CVector() at P 12416, CColLine() at U 14062 and operator/ at P 15986.
  - CMatrix's operator*= is at P 20597, ahead of CCollisionData::GetNoOfSpheres at U 21273.
  - Collision.obj has no CTimer, CDraw or CVector2D copy, so nothing else moves.
- tools/gen-ide.py has the header's through name and unit, and ide/ is regenerated.

The order came from a search (one-unit compiles), not from a known original list. These orders give 0:
- Maths.h, Draw.h, Timer.h, Vector.h, ...;
- Timer.h ahead of Vector.h with Draw.h last;
- Draw.h and Timer.h first without `<new>`, but with only 364 bytes of margin.

This one has the widest margins (1,646 / 1,924 / 676).

Measured on main 295622c10:

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 32 in 13 objects | **31** in 12 |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| `.text` in place (LINK 7) | 0x42a8f3 | 0x42a969 |
| objects at the original's address | 870/883 | 871/883 |
| LINK 7 image (`--link-only --link7`) | 3,201 bytes differ | **2,977** (-224) |
| strict | 20,027 exact, 0 SUSPECT | 20,071 exact, 0 SUSPECT |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump); objcmp: only Collision.obj's sections differ, in order and in cl's numbered `$L`/`$T` EH labels (with those normalised, all 160 functions and every other section are byte-identical); cwprobe --full all -9..+14 at 0, every room as main's; `count-windows.py --shifts -2:2 --check` passes (Collision.cpp hosts no count-fragile function); `gen-ide.py --check` passes.
