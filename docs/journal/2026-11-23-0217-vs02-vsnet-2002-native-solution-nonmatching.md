# 2026-11-23: #3739 (vs02) VS.NET 2002's native solution: NonMatching compiled by VS.NET 2002, Matching temporary

**Done:**
- **`tools/gen-ide.py` writes `ide/vs2002/`** ([ide/README.md](../../ide/README.md#vsnet-2002-vs2002-3739)), from the
  same file list and GUID scheme as the NMake projects:
  - `gtasa.sln`, solution format 7.00: `ConfigName.0 = Matching`, `ConfigName.1 = NonMatching`, gtasa depending on
    game and renderware (`ProjectDependencies`). Matching builds gtasa alone (the other two have no `Build.0` in it).
  - `game.vcproj` (7.00, `ConfigurationType="4"`, one configuration, NonMatching): every game file of `src/Game`,
    compiled by VS.NET 2002's own cl 13 with build.py's flags as compiler settings (Optimization 2, ExceptionHandling,
    RuntimeLibrary 0 = /MT, DefaultCharIsUnsigned, EnableFunctionLevelLinking, /nologo, no debug information,
    `NONMATCHING`). The precompiled header is made as build.py makes it: the generated units `precompiled.cpp` and
    `precompiled_c.c` (empty but for a comment) are `UsePrecompiledHeader="1"` (/Yc) through the forced include
    `Game/precompiled.h`, into `gtasa.pch` and `gtasa_c.pch`, and every other file is /FI and /Yu of it (the two C
    files of the game take the C one per file). `IgnoreStandardIncludePath` (/X) and `AdditionalIncludeDirectories`
    give cl exactly build.py's headers in its order: src, the RW SDK's, deps/vc7's INCLUDE and Platform SDK, the
    DirectX 9.0b SDK's last. `gta_sa.rc` is excluded from the build (the link takes build/rsrc's .res).
  - `renderware.vcproj` (`ConfigurationType="10"`, a Utility project): every `.c` of `src/RenderWare` has a custom
    build step running `deps\vc6\BIN\CL.EXE` with build.py's RenderWare flags, /X and the same include path,
    writing `$(IntDir)\<build.py's stem>.obj` (two files are stdkey.c). **Why custom build steps and not a Makefile
    project:** VS.NET 2002 can't take another cl as its compiler, but a step per file keeps each file's compile, its
    errors, its out-of-date check and Compile on one file in the IDE, which a Makefile project gives to a script.
    The pattern is the installer's own: `SAMPLES/VCSHARP/GENERAL/LOCALIZEDHELLOWORLD/RESOURCES/RESOURCES.VCPROJ` is a
    `ConfigurationType="10"` project of per-file `VCCustomBuildTool` steps.
  - `gtasa.vcproj` (`ConfigurationType="0"`, `VCNMakeTool`): NonMatching runs `ide.cmd build NonMatching --compiled
    build\ide\vs2002\NonMatching`; Matching runs `ide.cmd build Matching`, the matching build, as the NMake projects
    do. **That's temporary** until LINK 7.0 links the matching exe (#3736).
- **`link7.py --nonmatching --compiled DIR`**: links the objects found in DIR (by build.py's stem, else by the file's
  own name, cl's default in a project) instead of compiling; a source with no object there is an error naming it.
  Everything else is the --nonmatching link as it was. **`ide.py ... NonMatching --compiled DIR`** runs only that,
  doesn't ask for GNU ld, and its Clean removes only the link's output.
- README, ROADMAP (Phase 3) and workflow.md updated.

**Why the link isn't VS.NET 2002's linker step:** what LINK is given is derived from the matching build: the object
order from ld's map, asm/'s objects, the weak externals for config/aliases' names, RenderWare's archives
(config/archives.csv) and the import libraries LIB makes from config/imports. Until Phase 2 makes those build
products, a VCLinkerTool step would have nothing to be given, so link7.py stays the link and the compiles are
native.

**Verified here (Linux, no VS.NET 2002: `deps/vsnet2002` is the installer and an image with one DLL, and nothing was
installed, so devenv couldn't run):**
- The formats come from the installer (7-Zip lists it; 442 `.vcproj` and 499 `.sln` extracted): no BOM, `<?xml
  version="1.0" encoding = "Windows-1252"?>`, each element's `>` or `/>` on its last attribute's line, `File`
  elements always closed by `</File>`, `FileConfiguration` with `ExcludedFromBuild`, and `UsePrecompiledHeader` 1 for
  /Yc (stdafx.cpp in `SAMPLES/VC/MFC/OLE/AUTOCLIK/AUTODRIV/AUTODRIV.VCPROJ`), 3 for /Yu; RuntimeLibrary 4 = /ML and 5
  = /MLd in Release and Debug samples, so 0 = /MT. `ConfigurationType` 0, 1, 2 and 10 are in the samples or the
  wizards; **4 (static library) is in neither**: the Win32 wizard sets `typeStaticLibrary`, whose value 4 is
  VCProjectEngine's, unchecked here.
- All three `.vcproj` parse as XML; `gen-ide.py --check` passes and a second run writes nothing.
- **The projects played under wine** (scratch script `play2002.py`, which reads the `.vcproj` files, turns each
  file's settings into the cl switches VS.NET 2002 gives them, and runs the custom build steps as batch files from
  `ide/vs2002`): 469 compiles, 0 failed, the two /Yc units first. Then `ide.py build NonMatching --compiled
  build\ide\vs2002\NonMatching` linked `build/link7/gta_sa_nonmatching.exe` (40 weak externals, none absolute).
- **The objects against link7.py --nonmatching's own** (section contents, relocations and symbols, the `.debug$S`
  and `.file` paths and label serial numbers aside): 462 of 467 the same. The other five, Camera.cpp, Stats.cpp,
  Events.cpp, PedGroup.cpp and d3d9convrt.c, are count-fragile and all matching, so build.py --nonmatching compiles
  them without `NONMATCHING`, and the project defines it everywhere: Camera.h's `#ifdef NONMATCHING` members and
  d3d9raster.h's declaration move their symbol numbers (AnimManager.cpp's labels all moved by 16, with the same code).
  Defining it per file as build.py does would make the project change whenever a file's last function matched, so
  `gen-ide.py --check` would fail on every such pull request; everywhere is the configuration's meaning anyway.

**Needs the maintainer on Windows with VS.NET 2002:** opening `ide\vs2002\gtasa.sln` (and that 4 is a static
library in 7.00); building NonMatching (the /Yc units first, the custom build steps run from the project's folder,
the relative include paths, LINK's output in the Output window); Matching through ide.cmd; Rebuild and Clean of
each; setting the debugger's command and working directory (`deps\game`) by hand, as 7.00 keeps them out of the
`.vcproj`.

**Learned:**
- VS.NET 2002's installer has the samples and wizard scripts to take 7.00's formats from, readable with `7zz l -slt`
  / `7zz x` without installing anything; its `MAKEFILEAPPWIZ` and `WIN32WIZ` `DEFAULT.JS` name the enum values a
  project uses (typeUnknown, typeStaticLibrary, pchCreateUsingSpecific...).
- `NONMATCHING` now changes only Camera.h and d3d9raster.h: the drafts are compiled in both builds and the linker
  script picks, so a build that defines it everywhere differs from build.py's only in count-fragile files.
- cl's objects differ from one build to another only in the paths of `.debug$S` and `.file` (and the COFF
  timestamp), so objects from two folders can be compared with those masked.

**Next:** the maintainer tries it in VS.NET 2002. Once #3736's matching LINK 7.0 link exists, the Matching
configuration becomes the game's and RenderWare's projects compiled without `NONMATCHING` and the matching link with
the SecuROM pass as a post-build step.
