# 2026-12-04: pdb1, build.py --pdb: a PDB with types and lines for the original compact exe

**Job:** the user asked (2026-12-04) for a richer PDB for the original compact exe, with types, line numbers and locals
for our source, compiled with `/Z7`, so that `src/` can be stepped through on the original exe. The matching link has
had `/DEBUG` since dbg ([2026-11-24](2026-11-24-0229-dbg-link-70-links-with-debug-as-the-original-did.md)), but its PDB
has publics and section contributions only.

**Done:**
- `tools/build.py --pdb` (`pdb_build`): every unit of the projects' Matching (cl 13's and VC6's) and the libraries from
  `thirdparty/` compiled with `/Z7` added (`DEBUG_INFO`, in `settings_of`), RenderWare's `.asm` with ML's `/Zi`, into
  `build/pdb/` with its own compile cache, precompiled headers and library objects (`pdb_requested`); LINK on the same
  `link/gta_sa.rsp` in `build/pdb/link7` (`link7.rebased` makes the response files' `..\` paths absolute there), then
  `postlink.py`'s passes. Outputs: `build/pdb/gta_sa.exe` and `build/pdb/gta_sa.pdb`. The default build and its cache are
  untouched: the only paths that change outside `--pdb` are behind `PDB_BUILD`.
- Precompiled headers with `/Z7`: the `/Yu` objects refer to the `/Yc` compile's object for the header's types. Without
  it LINK warned LNK4206 for the 11 units on ide/pch/'s headers and linked them with no debug information. Those
  objects are now kept beside their `.pch` (`pch_object`) and given to LINK after the response file's objects (checked
  to have no section LINK lays out). The `--pdb` cache keys a `/Yu` object by the `.pch` file's digest too, since each
  `/Yc` gives a new signature (a first run's cached objects named a header that had since been made again).
- README (Build) says what `--pdb` gives and how to load the PDB in IDA, x32dbg and WinDbg; docs/decompiling.md has
  [A PDB for the compact exe](../decompiling.md#a-pdb-for-the-compact-exe-buildpy---pdb).

**Learned:**
- *The layout.* With every object `/Z7`'s, the exe didn't match: 574,889 bytes differed. Against the matching build's
  objects, 46 of 473 differed. 45 cl 13 game objects had the same sections with the same bytes in another order: 2 to 8
  header inline copies trading places in 43 of them (up to 0x130 bytes), and whole runs in `cover.cpp` (36 of 94
  functions, up to 0x9e0) and `messages.cpp` (17 of 31, up to 0xf80; `AddMessageWithNumber` comes out last). One VC6
  object, `ssematbl.c`, has different code: `_rpSkinIntelSSEMatrixBlend2Weights` keeps a variable its `__asm` block uses
  on the stack, 16 bytes more (576 to 592), which moves everything after it.
- */Zi and /Zd.* `/Zi` gives the same orders and the same ssematbl code as `/Z7`. `/Zd` (line numbers only) gives the
  matching build's for both messages.cpp, Fire.cpp and ssematbl.c. Fire.cpp's symbol numbers are the same under `/Z7`
  (`il-dump.py`), so it isn't the count-fragile serials: full debug information changes when cl 13 emits a function or
  an inline copy (the waiting of docs/symptoms/2026-11-21-2244-*), and only that.
- *What it does about it.* `reorder_sections` puts each of the 45 objects' section tables in the matching object's
  order (section headers and the symbols' section numbers only; each debug section after its parent), and
  `pdb_objects` compiles ssematbl.c with `/Zd` (its lines but no locals); a unit `/Zd` changed too would get the matching
  object. With that, `build/pdb/gta_sa.exe`'s sha256 is link/gta_sa.sha256's (23343eaae1b8ec10...).
- *The PDB* (15,969,280 bytes, VC7 format). Read with VS.NET 2002's DIA SDK (`msdia20.dll`, from the VS.NET image's
  `VISUAL STUDIO SDKS/DIA SDK`, used from a scratch folder, no registration) by a small query program: 869 compilands,
  20,153 functions (18,734 with line records), 5,623 UDTs, 871 enums, 1,267 typedefs, 909 source files. All 20,153
  function records are at addresses where the matching link's map has a symbol. `CGame::Initialise` at 53bc80 (game.cpp
  lines 209-233, `pDatFile` at +4), `CMessages::AddMessageWithNumber` at 69e360 (one of the reordered objects:
  messages.cpp lines 660-696, its ten parameters and `char TestString[800]` at -800), `RwFrameDestroy` at 7f05a0
  (baframe.c, VC6). VS.NET 2002's `dbghelp.dll` loads it at 0x400000 and gives the same lines, parameters and locals;
  given the compact exe alone it finds nothing (the debug directory is zeroed), while Wine's `dbghelp` finds
  `gta_sa.pdb` next to the compact exe by name (locals yes, its line lookup fails on this PDB). llvm-pdbutil can't read
  it (VC7's TPI); no cdb or x64dbg was at hand, so the debuggers' loading steps in the README aren't tried.
- Locals in registers aren't in it: cl 13 at `/O2` describes only frame locals and parameters.

**Decided:** reordering the objects' section tables, not leaving the 45 units out, as leaving them out would drop the
types and locals of Automobile, Vehicle, Camera, PedGroup and 41 more. It's `--pdb` only; the matching build has no
per-file flag or step.

**Gates:** all passed on the final tree (build.py `matches`; gta_sa.exe and gta_sa_original.exe 23343eaae1b8ec10;
try-func --all 0 failed; --nonmatching --link-only built; check-relocation 0 unexplained; count-windows --check;
gen-ide --check; check-build-tools 0 problems; securom --check-tool).
