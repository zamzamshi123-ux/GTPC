# 2026-11-25: sp1, VS.NET 2002 SP1's cl 13 gives the same objects as the RTM's

**Asked:** the maintainer asked (2026-11-25) whether the game was built with VS.NET 2002 SP1's compiler instead of the
RTM's 13.00.9466. pchm2 left that as one lead for the 17 units that only come out in the original's function order
under an empty precompiled header ([journal](2026-11-25-1340-pchm2-the-empty-precompiled-header-units-arent-a-separate-project.md)).
The game shipped in 2005, and SP1 (KB837234) came out early 2005. The maintainer downloaded
`VS7.0sp1-KB837234-X86.exe` (sha256 d2e45d4c...) from the Internet Archive's copy of Microsoft's URL. Nothing in deps/
was changed: the measurement used a scratch copy of deps/vc7 with SP1's compiler DLLs swapped in, reached through a
local change to `tools/vc7.py` that isn't committed. Measured at 8529b0773, which `matches`.

## Done

- **What SP1 replaces.** The patch's payload cabinet (c2.cab, MSI file keys such as
  `FL_c1xx_dll_ENU_X86.3643236F_...`) has full files, not deltas. Against deps/vc7/BIN:

  | file | RTM (deps/vc7) | SP1 |
  |-|-|-|
  | CL.EXE | 13.00.9466 | not in the patch: the driver stays 9466 |
  | C1.DLL, C1XX.DLL, C2.DLL | 13.00.9466 | 13.00.9955 (same sizes: 917504, 2105344, 1753088) |
  | LINK.EXE | 7.00.9466 | 7.00.9955 |
  | NMAKE.EXE, MSVCR70.DLL | 9466 | 9955 |
  | LIB/LIBCMT.LIB, LIBC.LIB (and the debug and MFC/ATL libraries) | RTM | rebuilt |

  ML.EXE, LIB.EXE, CVTRES.EXE, MSPDB70.DLL and the compiler's headers aren't in it (the only CRT header is io.h).
  `c2_dll_5` (12.99.9955) is the managed code generator (it names MSVCCEE.LIB), not x86's.
- **The build under SP1.** A copy of BIN with C1.DLL, C1XX.DLL and C2.DLL from SP1, INCLUDE, LIB and PLATFORMSDK
  linked to deps', and the scratch folder named so that build.py's compile cache keys it apart from deps/vc7. Two
  things to know for a rerun: the RTM's `.pch` files in build/pch are refused (C1853, "from a previous version of the
  compiler"), so build/pch has to go with each switch; and the folder has to be at `<x>/deps/<name>` with
  `<x>/deps/dx90bsdk`, as three units' `#include "../../../deps/dx90bsdk/..."` is found from the system INCLUDE folder.
  - `build.py` ends in `matches`, both exes' sha256 as config has them.
  - `try-func.py --all`: 0 failed (18441 matches).
  - The 742 game objects of build/src (with the `.ready` copies) against the RTM's: every section's data, every
    relocation, the section headers and the symbol table are the same. Only `@comp.id` (build 9955, against 9466),
    the string table's `Microsoft (R) Optimizing Compiler Version 13.00.9955` and `.debug$S` differ. The 198
    RenderWare objects (VC6) are the same file for file.
  - `build.py --nonmatching`: the 84 objects of build/src-nonmatching (every draft) differ in the same three things
    and nothing else.
  - `link7.py --emulate-order --compare`: 178 of 11735 functions out of place in 82 objects, as on main. With SP1's
    LINK.EXE too (its Rich header says prodid 61, build 9955), the output is the same line for line.
  - So the 17 units' order, the `.bss` order of every object (pch4's and ord4's checks read it from the same objects)
    and the count-fragile functions' bytes can't change. `count-windows.py` over all 19 count-fragile functions, shifts -8
    to +8, gives the same windows under both, character for character (PedGroup's 5f8180 `-1 +4`, Stats' 55a780
    `-0 +0`, ...).
- **The original's C runtime is the RTM's.** SP1's LIBCMT.LIB changes the code of 3 of its 718 members:
  filter.obj, read.obj and wcsxfrm.obj (44 more differ only in their timestamp: the `tcmap`/`almap` objects with
  no machine type). Searching the original exe for each one's `.text` with relocations masked, the RTM's
  read.obj (`_read`, 461 bytes) is at 82b44a and SP1's (463 bytes) is nowhere. filter.obj and wcsxfrm.obj aren't
  linked. mbtoupr.obj's `.text` is 1-aligned (60101020) in both, so SP1 doesn't explain #3736's 2 bytes either.
- The original exe has no Rich header (it's a dump), so it can't say which compiler made its objects.

## Learned

- SP1's compiler doesn't generate different code for this game: not one byte of any game object, matching or draft,
  differs from the RTM's. Whatever SP1 fixed in C1/C1XX/C2, the game's sources don't reach it.
- The original's `_read` is the RTM's, and SP1's installer replaces Vc7/lib/LIBCMT.LIB. A machine with SP1 would
  have linked SP1's `_read`, so the original was most likely linked on an RTM install. Not proven: a LIBCMT from
  elsewhere would do it too.

## Decided

- **SP1 doesn't explain the 17 units, nor anything else measured.** The game's compiler stays deps/vc7's 13.00.9466,
  as docs/decompiling.md#compiler says: SP1 would cost a deps change and a new deps zip for no change in any object,
  and the CRT points to the RTM. Confidence: high that SP1's cl makes no difference; fairly high that the original
  wasn't built on SP1.
- pchm2's other lead stays open: inline bodies the `/Yc` object emits as COMDATs.

## Next

- Nothing for SP1. The 40 functions stay counted under "built under an empty precompiled header".
- Scratch: scratchpad/sp1/ (`scripts/strict.py` the object compare, `crtdiff.py` and `findobj.py` for the
  libraries, `compid.py`, `rich.py`; `tc/deps/vc7sp1` the scratch toolchain), backed up to
  ~/.cache/gtasa-maintainer/sp1/ without the binaries.
