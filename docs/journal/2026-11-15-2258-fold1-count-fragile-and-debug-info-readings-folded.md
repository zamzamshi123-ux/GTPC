# 2026-11-15: fold1, the count-fragile and debug-info readings folded by hand

**Done:** 28 long write-ups of 2026-11-14 and 2026-11-15 folded into decompiling.md, each keeping a `Folded into`
line, and two marked `Superseded by`.

- **Count-fragile functions** (8): a literal-heavy function's window set by its own body, definition order standing in
  for pads, a header edit against a top-of-file shift and the ab0136e52 maps (0845), declaration costs, and Camera.cpp's
  joint map, its pins placed where the DWARF puts them, Camera.h completed, and the pads standing in for drafts.
- **The original's debug info** (18): macros at one column (SECTOR_FROM_COORD, RADTODEG, the bracketed LOD macros,
  a macro's own parentheses, `MIN` when the argument is called twice), columns as name lengths and brackets, row-less
  lines, location lists, member lines and the header AST comparison, accessors the DWARF declares, reference getters
  with no inlined entry, and mobile's order losing to PC's.
- **Static initialisers** (2): libGTASA's header lists and Steam's case-blind link order settle a header-constant
  block's file.

**Decided:** 2026-11-15-0141 (an `/FI` pad file isn't a uniform shift) and 2026-11-15-0106 (comment lines move window
edges) were retracted by fresh compiles in 0845 and 0251: both came from the compile cache before #2572. Both ideas
could come back from an old map, so the count-fragile section says they were wrong and why; 0141's refinement (a header
edit isn't a top shift) still holds and is in the text.

**Next:** CMaths and CVector's headers, inline copies, tools, exception handling and the rest of 2026-11-13 to 11-15;
then 2026-11-07 to 11-12's long files; then the link pass.
