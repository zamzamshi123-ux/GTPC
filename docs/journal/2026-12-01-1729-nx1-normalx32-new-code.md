# 2026-12-01: NormalX32 takes new code without config/ edits (nx1)

**Done.** Asked whether a developer changing code in the IDE projects' NormalX32 (the non-matching build) has to
update config/'s CSV files. Tried it in a worktree after a Compact build, without touching config/, in
src/Game/Core/Clock.cpp and Timer.cpp: (a) a matched function's body changed and made bigger
(CClock::Initialise, 80 to 144 bytes), (b) a new non-static function called from another unit (Timer.cpp), (c) a
new static function, a new .bss global and a new initialised .data global, (d) a new file, ModderExtra.cpp, called
from Clock.cpp.

| Case | `build.py --nonmatching` (GNU ld) | `link7.py --nonmatching` (LINK 7.0) |
|---|---|---|
| (a) | links, the new body in the exe | links, the new body in the exe |
| (b) | `undefined reference to ?ModderClockHook@@YAXI@Z` | links, the call and the function in the exe |
| (c) | `?daysInMonth@CClock@@2PAEA's section ... is 20 bytes, and config/data/ has 12`, the .bss one the same; a static alone: `undefined reference to _local_src_Game_Core_Clock_?ModderStaticSum@@YAII@Z` | links, all of it in the map |
| (d) | `undefined reference to ?ModderExtraFunc@@YAXI@Z` | `LNK2019: unresolved external symbol ... ModderExtraFunc` |

(b) first called the new function only from its own file, and cl 13 inlined it there even when it was defined after
the caller, so nothing was missing; a call from another unit is what shows it.

**Learned.** ld's non-matching link places every section by config/ (ready_object renames whatever has no row to
.unused, and the script discards it), and holds a matched file's data to config/data/'s sizes. No CSV edit fixes that:
a row is an address of the original's, and new code has none. LINK takes whole objects (/OPT:NOREF), so only a new
file was missing there, as link7.py takes its inputs from the matching build's map; a header-only config/data/ file
for it doesn't help (it gets compiled, but the map gives it no place). The NMake projects ran build.py --nonmatching
first and stopped at its failure, so NormalX32 failed in (b), (c) and (d).

**Decided.** NormalX32's NMake step is link7.py --nonmatching alone (tools/ide.py), with no GNU ld needed for it.
link7.py --nonmatching links a C or C++ file of src/ that nothing is placed from after every object of the
reference link's, compiled with NONMATCHING (new_sources: none in the tree today, 473 of 473 files are placed).
`--compiled` takes an absolute folder too (it was joined to the root). With all four cases at once,
`ide.py build NormalX32` and `ide.py build NormalX32 --compiled` (the objects in a folder, as vs2002's projects
give them) link, and every new name is in build/link7/gta_sa_nonmatching.map; without the new file's object,
`--compiled` says `no object in ... for 1 files (src/Game/Core/ModderExtra.cpp)`. A new file has to be added to git
before gen-ide.py lists it (it reads `git ls-files`), which vs2002 needs to compile it. build.py --nonmatching stays a
gate for the tree's own code. ide/README.md has a "Changing the code in NormalX32" section.

Played under wine (tools/playtest.py, its own prefix and Xvfb), LINK's exe with all four changes reached the main menu,
a new game and the intro cutscene, with 0 faults, still running at the end.
