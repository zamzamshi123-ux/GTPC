# try-func --all's VC10 side compiles without the precompiled header, so a header must declare every parameter type it uses itself

Family: tools

**Symptom:** a declaration added to a header builds and matches with cl 13, and `try-func.py --all` fails anyway in a
unit with dual functions, with a compile error from VC10: an undeclared type in the new declaration's parameters.
dod (#3850) hit it adding libGTASA's DWARF-only `FindDoorsEntitiesSectorList(CPtrList &, bool)` to garages.h: the VC10
compiles of garages.cpp and tag.cpp failed.

**Try:** declare each new parameter type in the header itself (a forward declaration is enough), and don't rely on what
the precompiled header brings in. Every cl 13 file of the game is compiled with `/FI` and `/Yu` of
src/Game/precompiled.h ahead of its own includes (build.py's `pch_flags`), so cl 13 saw `CPtrList` through it. The
VC10 side of a dual function (`tools/dual.py`'s `compile_source`) is compiled with the game's flags and include paths
only, no precompiled header, so it sees just the file's own includes, and garages.h has no `CPtrList`. carctrl.h shows
the fix: `class CPtrList;` (carctrl.h:32) ahead of `RemoveDistantCarsSectorList(CPtrList &)` (carctrl.h:151), which dod
landed. `--all` runs that side only where `deps/vc10` and the Steam exe are, and says when it skipped it, so a run
without them (the pipelines') doesn't catch this. garages.cpp has 10 dual functions and tag.cpp 2. dod left FindDoorsEntitiesSectorList out (a lead in
`~/.cache/gtasa-pc/enum/dod-result.txt`).
