# clang's DWARF names only the C2/D2 constructor, so a lookup by the C1/D1 symbol finds no subprogram

Family: tools

**Symptom:** a DWARF sweep reports "no DWARF for ours" for a constructor or destructor that the line-diff sweep does
compare. libGTASA has the complete-object symbol (`...C1...` / `...D1...`), and no `DW_TAG_subprogram` carries it.

**Try:** look the function up again under the base-object name (C2/D2). In libGTASA the complete constructor or
destructor symbol is an alias of the base one, and the subprogram's `DW_AT_linkage_name` is the base name. p3d's `csweep4.py` (#3574, `fm/p3d/kit/`) does that retry, and the 638 functions the line-diff sweep alone
had compared now compare in the DWARF sweeps too. This applies to finding the DIE only: the code and rows are the same
function either way.
