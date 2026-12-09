# 2026-11-25: ide2, VS.NET 2002's matching build linked by LINK 7.0, ready for the switch (#3739, #3740)

**Job (maintainer):** Phase 3 prepared for the LINK 7.0 switch: ide/vs2002's Matching a native VS.NET 2002 build
that links with LINK 7.0 exactly as `link7.py --matching` does, then postlink.py as a post-build step, behind
build.py's `LINK7_BY_DEFAULT` or as a configuration of its own until it flips; NonMatching kept; the NMake projects
checked against build.py's `--link7`/`--ld`; ide/README.md saying how each configuration builds today and after.

**Done:**
- *ide/vs2002 has a MatchingLink7 configuration* ([ide/README.md](../../ide/README.md#vsnet-2002-vs2002-3739)):
  game and renderware get a `Matching` configuration (the same compiles as NonMatching's without `NONMATCHING`, as
  build.py's matching build compiles every file, into build\ide\vs2002\Matching), and gtasa's MatchingLink7 is a
  Utility project: its custom build step is `ide.cmd link Matching --compiled build\ide\vs2002\Matching` (LINK 7.0's
  link), its post-build step `ide.cmd postlink Matching --compiled ...` (postlink.py's passes, both exes, each held to
  its sha256, a differing function an error on its file). The step's output is a file nothing writes, so it runs at
  every build: LINK's inputs are more than the projects' objects.
- *Behind the switch:* gen-ide.py imports build.py's `LINK7_BY_DEFAULT`. False (today): the solution has Matching
  (gtasa runs build.py, as before), MatchingLink7 and NonMatching. True: MatchingLink7 is written as Matching and
  build.py's Matching goes from the solution, so the switch's pull request flips the constant and runs gen-ide.py.
  `gen-ide.py --check` stays a function of the file list and that constant. The NMake projects' files are the same
  either way (checked by generating with the constant True into a scratch folder): ide.py follows it at run time.
- *link7.py:* `--matching --compiled DIR` links an IDE's objects in place of build.py's (found as for `--nonmatching
  --compiled`), everything else as `--matching`; `--only-link` and `--only-passes` are its two steps;
  `check_matching(folders)` gives the SecuROM pass the folders the objects are in (DIR's subfolders, one a project).
- *ide.py:* actions `link` and `postlink` for `Matching --compiled DIR` (and `build`, both); its Clean of that link
  removes LINK's exe and map and the two exes. With `LINK7_BY_DEFAULT`, Matching's Clean also removes
  build/link7/gta_sa.exe and its map. The capstone check is skipped for `link` (only the passes need it).
- ide/README.md: a table of each project and configuration today and after the switch, the vs2002 table with
  MatchingLink7, why the link isn't a `VCLinkerTool`, GNU ld's requirement, the post-build step. ROADMAP.md Phase 2
  step 8 and Phase 3. tools/README.md's ide.py row.

**Why not VS.NET 2002's own linker tool:** tried first. What LINK is given is link7.py's: the objects in the
original's order with asm/'s among cl's, each weak external after the object that asks for it, RenderWare's
archives, the import libraries, the LIBCMT copy; it changes as functions match. A `VCLinkerTool` can take it only
from the project file (which follows the file list alone) or a response file named in its options, and:
- VS.NET 2002 runs `link.exe @<its own .rsp>` (VCProjectEngine.dll's strings: the tool's switches, `link.exe`,
  `.rsp`), and LINK 7.0 doesn't read a response file named inside another: `@..\..\build\link7\ide\inputs.rsp` in
  one is `LNK1181: cannot open input file '@..\..\build\link7\ide\inputs.rsp'` (deps' LINK under wine).
- LINK expands a wildcard (`objs\*.obj`), but in the folder's order: 60 objects named by their order and written
  shuffled linked in neither order under wine.
- 7.00's linker tool has no `FixedBaseAddress` or `LinkLibraryDependencies` (VCProjectEngine.dll has neither name),
  and a dependency's static library is linked by itself; `DelayLoadDLLs` adds `DelayImp.lib`; `$(NoInherit)` is
  there. None of it is needed with the link as a custom build step.

**Tested (Linux, wine; VS.NET 2002 isn't installed here):**
- `gen-ide.py --check` 0, a second run writes nothing; NonMatching's parts of game.vcproj, renderware.vcproj and
  gtasa.vcproj are unchanged (the diff only adds the Matching ones).
- *The IDE's matching build played* (a scratch script reading game.vcproj's and renderware.vcproj's Matching
  configuration and running cl 13 with the switches VS.NET 2002 gives for those settings, `/EHsc` for
  ExceptionHandling, from ide/vs2002, the /Yc units first, the rest batched; and renderware's 96 custom build steps
  from ide/vs2002): 372 game files and 96 RenderWare files compiled, none failed. Then from ide/vs2002, `ide.py link
  Matching --compiled build\ide\vs2002\Matching` and `ide.py postlink ...`: build/link7/gta_sa_original.exe (sha256
  3b903bfd...) and gta_sa_patched.exe (562f9d0b...) are byte for byte `link7.py --matching`'s on build.py's objects,
  18 weak externals each, the inputs the same but for the objects' names. Both end in `doesn't match` (the function
  order, #3750), which the post-build step reports as GTASA0001 and a GTASA0002 per function on its source file.
- *NonMatching* played the same way and linked by `ide.py build NonMatching --compiled build\ide\vs2002\NonMatching`
  from ide/vs2002: 18 weak externals, `built build/link7/gta_sa_nonmatching.exe`.
- *The commands the projects run, from their folders:* from ide/vs2002, `build.py --link-only --link7` and
  `link7.py --matching` end in `doesn't match` (#3750), `build.py --link-only` in `matches`, `build.py --nonmatching
  --link-only` and `build.py --nonmatching --link7` in `built`. From ide/vs2010, `ide.py build Matching` ends in
  `matches` and `ide.py build NonMatching` in `built`.
- *The switch, tried and put back* (`LINK7_BY_DEFAULT = True` in a scratch edit, with the profile's GNU ld taken
  off the PATH, `command -v i686-w64-mingw32-ld` empty): from ide/vs2010, `ide.py build Matching` is build.py's
  LINK 7.0 build, ending in `doesn't match` with 11 GTASA errors; `ide.py build NonMatching` is `build.py
  --nonmatching` alone, `built build/link7/gta_sa_nonmatching.exe`. Neither asked for ld. Then back to False and
  `ide.py build Matching` matched again.
- **Found and fixed:** `ide.py build` without `--compiled` (every NMake project's Build, and vs2002's Matching) failed
  on main with `AttributeError: 'function' object has no attribute 'LINK7_BY_DEFAULT'`: sw's check in `missing()`
  reads `build.LINK7_BY_DEFAULT`, but ide.py's own `def build(...)` had taken the module's name by then. The
  function is `build_configuration` now. vs2002's NonMatching didn't hit it, as `--compiled` skips that check.

**For the maintainer on Windows:** in the pull request.

**Gates:** see the pull request.
