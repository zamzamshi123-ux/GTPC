# A file's plain globals come before its header constants in `.bss`, and its function statics in sections of their own

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Seen:** compiled with `cl` 13 (`/O2 /Gy /GX /MT`) from a scratch file that includes the six header constants of
Camera.h and handlingMgr.h, `llvm-objdump -t` gives:

- a zero-initialised file-scope global (`void *CQuadTreeNode::ms_pQuadTreeNodePool;`, `char gString[352];`) at the start
  of the file's `.bss` section, and the six dynamically initialised constants after it, though the global is defined
  after the `#include`;
- an object with a constructor (`V gv;`) after the six constants, in the same section;
- each function's `static` (`static int s;`, `static V sv;` and its guard) in a `.bss` section of its own, after the
  file's main one; in a file with no plain globals (`static CAccidentManager *spAccidentManager` alone) the function's
  section comes first and the six constants get a section after it.

The original agrees wherever a file's globals are named: ColStore.cpp (`ms_pQuadTree`, `ms_pColPool`, the block, then
`gCollisionPosn`), BreakObject.cpp (`g_BreakablePlugin`, the block, `g_breakMan`), garages.cpp, restart.cpp, gangwars.cpp.

**So** a plain global right after a block in `.bss` isn't that block's file's: QuadTree.cpp's `ms_pQuadTreeNodePool`
(b745bc) follows the block at b745a4, so that block (`84e3e0`-`84e480`) is PtrList.cpp's, not QuadTree.cpp's.
PtrList.cpp includes `Pools.h`, as Route.cpp, Dummy.cpp, EntryInfoList.cpp and Task.cpp do, and all four have a block;
QuadTree.cpp includes only its own header. (#165 holds PtrList.cpp, so it stays in asm for now.)

And `numMatrices` (Placeable.cpp's plain `int`) after the block at b7421c says that block isn't Placeable.cpp's: its
constants at 863b4c come right before Physical.cpp's own `BILLS_EXTENSION_LIMIT` (863b58) in `.rdata`, so the six
initialisers at `84e220`-`84e2c0`, recorded under Placeable.cpp, are Physical.cpp's.

**Doesn't settle:** `84d9f0` (Debug.cpp's globals end at b717d0 and the block starts at b717d4, which fits either Debug.cpp
or Directory.cpp) and `84ea60` (accident.cpp's function static, then the block, then localisation.cpp: accident.cpp's
or inifile.cpp's).
