# 2026-12-03: VS.NET 2002 compiles the game and libjpeg with deps' cl as custom build steps (ide8, #4839)

**Done.** The user built `ide/vs2002/gtasa.sln` (Matching) in VS.NET 2002 on Windows XP. Everything compiled and
LINK linked, but the patcher failed: "the IAT's +2c is 0x4a41c8, not the dump's VirtualProtect ... the link's IAT
isn't the dump's imports in its order: 43 slots". `game` and `libjpeg` were static libraries built by VS.NET 2002's
compiler tool, so they used the installed cl with the command line the IDE builds from the settings, which lk12's
replay could only guess. Some objects came out different, and that changed the import order. As the user chose,
`tools/gen-ide.py` now writes both projects as Utility projects (`ConfigurationType="10"`, as `renderware` already
is), with a custom build step on each unit that runs `deps\vc7\BIN\CL.EXE` from the root:
- the command is `matching_steps`', the same one `ide/matching.targets` and vs2005 run (the canonical projects'
  flags, include folders and precompiled-header use or create, `/Fo` where link/'s response files name the object);
- `INCLUDE` is set in the step to deps' system headers;
- outputs are the object, plus the `.pch` for a creator, and a `.pch` user has that `.pch` as its
  `AdditionalDependencies`.

The creators (`event.cpp`, `ide/pch/precompiled_c.c` and `precompiled_*.cpp`) come first in game's files, in the
`Precompiled header` filter, which now holds `event.cpp` too. libjpeg's members run its library row's command. The
compiler-tool code for these two projects is gone (`VS2002_CL_SETTINGS`, `pch_settings`). `postlink`, `capstone` and
`securom` keep VS.NET 2002's own compiler and linker, since their bytes never reach the exe. ide/README.md says so.

**Verified.** sec1's `play2002.py` replay under wine, from an empty `build\`, took 2 min. The game ran its 38
creators in one wave and its 358 units in a second, then libjpeg's 36 and renderware's 124 + 14 LIB steps. The tool
projects built through their compiler tools, then LINK ran and the post-build event: the patcher passed, "the
SecuROM pass rewrote 204 of 204 functions", and `build\gta_sa.exe` is `23343eaae1b8ec10...`. A static check of all
four Utility projects found that, in the files' order too, every step's dependencies come from an earlier step.

For three units I compared build.py's cl arguments, captured from `vc7.run`, with the project's step:
- `event.cpp` (`/Yc`), `AnimManager.cpp` (`/Yu` of `precompiled_anim.h`) and `AnimBlendAssocGroup.cpp` (NotUsing)
  have the same switches and values (`/nologo /c /O2 /Gy /GX /MT /J`, the three `/I`, `/FI`/`/Yc`/`/Yu`).
- Only the paths differ. build.py compiles in a work folder with `/Fo<stem>.obj`, `/FI`s `build\pch\`'s copy of the
  header (byte-identical to src/Game's), and names its `.pch` by a digest.
- build.py puts the precompiled-header switches before the `/I` folders.

**Learned.** A replay of the compiler tool proves nothing about the IDE's real command lines. Only a command line
the project spells out is reproducible across installs.

**Next.** The user re-tests `ide\vs2002\gtasa.sln` Matching in VS.NET 2002. VS.NET 2002 might order file steps
neither by outputs nor in the files' order, or might not run a Utility project's file steps on `.cpp` files the way
it ran renderware's `.c` ones. Either would show up as a `/Yu` unit failing for a missing `.pch` (C2859/C1083).
