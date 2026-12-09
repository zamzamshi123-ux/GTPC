# 2026-12-03: the vs2025 projects are what's compiled and how; build.py reads them (#4817)

**Done** (lk16, step (a) of the user's decision of 2026-12-03, "projects as the source"; the design is on #4817).
`ide/vs2025/gtasa.vcxproj` and `renderware.vcxproj` are now kept by hand and are the source of truth for the game's
and RenderWare's units. Their Matching configuration has, in Visual Studio's own metadata and conditions:

- each project's compiler, `MatchingToolchain` (`vc7` = cl 13, `vc6` = VC6 SP5);
- the switches (`AdditionalOptions`: `/O2 /Gy /GX /MT /J` for the game, `/G5 /Ob2` for RenderWare) and include
  folders (`AdditionalIncludeDirectories`), in a `Matching|Win32` ItemDefinitionGroup;
- the precompiled header: the game's definition is `Use` of `Game/precompiled.h`, forced in. The 15 no-PCH units are
  `NotUsing` with no forced include, and the 60 units on another header name it (`PrecompiledHeaderFile` and
  `ForcedIncludeFiles`). event.cpp is `Create` with no file (`/Yc` through its pragma), and so are the 22 units that
  make the other headers and C's, now checked in under `ide/pch/` (they were written by gen-ide.py into
  `ide/vs2002/`). Every list entry's evidence from build.py is an XML comment on its item, and each list's own
  comment is on its header's creator;
- the `.asm` units, as `MASM` items left out of Normal: RenderWare's three, and asm/'s two in gtasa. The port's two
  audio files are left out of Matching, and the Normal-only per-file settings (`ForcedIncludeFiles` of the C files,
  the port files' include folders) now have a Normal condition so that they don't reach Matching.

`tools/project.py` reads the projects with Python's XML parser, so it works on Windows and Linux alike. It
evaluates only the condition forms the files use and stops on anything else. `tools/build.py` answers `compiler()`,
`uses_pch()`, `second_pch_header()` and `pch_flags()` from it, and so do the tools that call them (try-func,
bss-order, il-dump, frame-model, verify-cache). `compile_placed` compiles the projects' Matching units, the same 473
files as config/matched's and config/data's sources. A file no project has gets the definitions of the project whose
units share the longest folder with it. build.py's 21 header lists, `NO_PCH_UNITS`, `CL_FLAGS`, `GAME_FLAGS`,
`RENDERWARE_FLAGS` and its own creator unit for C and the other headers are gone. `PCH_UNIT` stays only for
`GTASA_PCH_FILE` experiments and bss-order.py.

gen-ide.py no longer writes vs2025. It takes the other headers from the projects' creators and the flags from the
projects' definitions, and its `--check` also fails when a file of src/ isn't an item of gtasa or renderware (or an
item isn't there). The derived matching.targets, vs2005 and vs2002 change only in the creators' folder.

**Checked.** All 473 objects of build/src are the same as main's, section for section (data and relocations) and
symbol for symbol. The bytes that differ are the header's timestamp and the precompiled header's timestamp in a
comment record (8 bytes in a /Yu object), and ML's timestamp in the three .asm objects. The 62 units compiled under another header or in C now get their header
from ide/pch/'s units with the header forced in, where build.py used to compile its own `#include` unit. The compact
exe is 23343eaa... and every gate passes. VS 2026's MSBuild (18.12) builds the solution's Matching on the Windows
laptop from the edited projects.

**Next** (b): the libraries' projects get their Matching settings too (libsource.py reads them), matching.targets
becomes hand-kept and generic over the projects' items, gen-ide derives vs2010 from vs2025, and config/archives.csv,
config/libraries.csv's flags and config/link.txt go.
