# cl 13 drops a dead block's string literals unless its flag is a global, and libGTASA's DWARF keeps a const-0 local flag, so look there for a compiled-out block

Family: tools

**Symptom:** a tag keeps a dead debug block, and the pass looks for evidence that the original had it: a debug
string left in PC's `.rdata`, or a `bDebug`-style local in libGTASA's DWARF. dbg (round 8, 2026-11-26) checked what
each compiler leaves behind. The test files are in zsrv's scratch, `fm/dbg/t/s1.cpp` and `fm/dbg/t/d1.cpp`.

**Try:** don't look for strings on PC. Look for constant locals in libGTASA's DWARF.

- **cl 13** (/O2 /Gy /GX /MT, no /GF) never emits a string literal from a dead block: no `??_C@` COMDAT for a local
  flag, a `static const bool`, a `#define` 0 or `if (0)`. Only a global flag's block keeps the string, and that costs
  a test in the code. So no `.rdata` debug string can show a code-less block on PC. (CDebug::DebugLog is varargs, so
  it's a call either way.)
- **r15c** at -O2 -g, libGTASA's compiler, keeps `bool bDebug = false;` as a `DW_TAG_variable` with `const_value 0` in
  its lexical block, though the dead block has no rows. A `static const` or macro flag leaves no DWARF. The idiom is in
  libGTASA's DWARF: bDrawShadow, bIgnoreHeightCheck, skipShareTest, Do3dCheck, debugR/G/B, CRope's bPickUpObjects1/2.
  `fm/dbg/constvars.txt` lists every constant-valued local in libGTASA's DWARF (4290 rows).
- **Trailing row-less lines** before a function's closing brace are ordinary. In libGTASA's Vehicle.cpp, of 153 CVehicle
  functions, 13 have a gap of 2 and 81 a gap of 2 or more. `fm/dbg/kit/gaps.py SO MANGLED FILE` prints a function's
  row lines with their gaps.

So a mobile-text local flag at a site would show. None does at any of the dead-block sites dbg checked: #2721 (libGTASA's
ProcessSphereTriangle has only bWithin3, constant 1), #2739 (libGTASA's Normalise at :691 and DotPr at :692 are
consecutive, so the rows rule a block out), #2748 and #2781 (replay is PC-only: libGTASA's replay CU has types
only), #2881 (two row-less lines, libGTASA's :4193-4194, before the brace: room), #2970 (libGTASA's PrintMap is a
stub, :1750-1753). In the seven #4216 functions the only constant locals are CheckGrid's IsolatedNodes and
bAssertAtEnd and glass's C at libGTASA's glass.cpp:142, its live loop counter. A K route for a numbering probe would
need such a flag that ours lacks.
