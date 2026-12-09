# 2026-12-03: vs2025's Matching as MSBuild targets running the original tools (#4821)

**Done** (lk7). #4821 asked for the matching build's compile step out of build.py's in-memory lists. The plan was a
checked-in NMake makefile; the user then asked for vs2025's project to do it itself. So `tools/gen-ide.py` now writes
`ide/vs2025/matching.targets`, which `gtasa.vcxproj` imports in Matching only, after the C++ targets, so its `Build`,
`Rebuild` and `Clean` replace the Makefile project's (`ide.cmd` is no longer run by vs2025). It's made from
`link/gta_sa.rsp` and `link/lib/*.rsp`: every unit they name is an item with build.py's exact command (cl 13 or VC6,
`CL_FLAGS` with `GAME_FLAGS` or `RENDERWARE_FLAGS`, the precompiled header from `build.uses_pch` and
`second_pch_header`, the creators as vs2002 has them: event.cpp `/Yc` and `ide/vs2002/precompiled_*.cpp`), into
build.py's `build\src\<stem>.obj`. Then ML for asm/'s 2 files and RenderWare's 3, RC, libjpeg/libpng/zlib with
`config/libraries.csv`'s flags (libpng from a new generated copy, `ide/libpng-1.0.12/`, as `ide/jpeg-6b/`), LIB per
archive, LINK, the normal exe copied, and `postlink.py` for the compact exe (the one Python step). Each step is a
target with inputs and outputs (every header of `src/` is an input of every compile). Details in ide/README.md.

**Verified.** On the user's laptop, VS 2026's MSBuild built Matching from nothing in 2 min 6 s, 0 errors.
`build\gta_sa.exe` is `23343eaa…`. All 470 units, the 5 ML objects, the 61 library objects and the 14 archives equal
native `build.py`'s on the same machine, comparing sections, relocations and symbols. Left out of that comparison: the
COFF time stamp, `.debug$S` (the object's and source's paths), RenderWare's `#pragma comment(user)` dates and `.file`.
These differ in every compile anyway, as build.py's cache shows. The normal exe differs from build.py's only in LINK's
time stamps and PDB GUID (18 bytes). A rerun with nothing changed takes 5 s. Touching one .cpp recompiles only that
unit, then relinks and runs the post-link step (11 s). Clean works, and Normal doesn't see the targets. On Linux, the
same command lines run by a throwaway NMake makefile under wine's NMAKE (7 min 35 s, sequential) gave the same
objects and the compact exe.

**Learned.**
- cl 13 objects can't be byte-identical between two compiles, build.py's included. They hold the time stamp, the
  absolute object path and the source path as given in `.debug$S`, and `rwplcore.h`'s `__DATE__ __TIME__` comment.
- Weak externals' aux records name their default by symbol index, which those path records shift. Compare them by
  name.
- NMAKE 7: `!IF [set VAR=...]` sets the environment for the commands, and a makefile macro of the same name doesn't.
  `!EXIST("...")` can't take a parenthesis, even in quotes.
- Wine runs a Unix python from NMAKE, but its exit code comes back as garbage.
- MSBuild's CL task can't drive cl 13: it passes `/FS`, `/Zc:inline` and the like in a UTF-16 response file. Exec with
  target batching works.

**Next.**
- lk8's cl-built post-link patcher replaces `postlink.py`'s non-SecuROM passes in `GtasaCompact` (securom.py stays).
- vs2010 (MSBuild 4.0) could import the same targets.
- vs2005 and vs2002 still go through `ide.cmd` and `link7.py --compiled`.
- Compiles run one at a time. Parallel batches would need the MSBuild task with `BuildInParallel`.
