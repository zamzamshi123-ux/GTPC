# 2026-12-04: (num6) fxLoad.cpp's, Collision.cpp's and Fire.cpp's numbers (#4452)

num3's #4994 named these files' shared values (SECTOR_FROM_COORD, wheel counts, DT_ENGINE_FIRE_OUT) and explained
effects.fxp's version numbers; the rest had no note.

## Done

- Collision.cpp: TestLineBox_DW's outcode bits named (`LINEBOX_OUT_MIN_X` to `LINEBOX_OUT_MAX_Z`, invented, marked
  "real names unknown"), with the axis tests written as their pairs; a line on the sign-bit masks; and a comment for
  the rest (a triangle's 3 edges, epsilons, the 1.0e24f "farther than any hit", the tuning globals).
- fxLoad.cpp: the block comment now also says why textureInfo[0..3] and matTemp[0..11] are written by position, and a
  line for the "PC.txd" written over ".fxp".
- Fire.cpp: a comment for its tuning (random-mask chances, the effect's offsets and colours, the glow's sizes) and the
  glow coronas' address + 0..3 ids; Fire.h's FIRE_* name the shared ones.

## Decided

- `#define`s only, no new includes. Same bytes. Android writes all the values left bare as literals too.

`tools/bare-literals.py --per-file`: Collision.cpp 56 → 49; fxLoad.cpp 68 and Fire.cpp 44 are covered by block
comments, which the scan doesn't see.
