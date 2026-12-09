# Roadmap

Where the project is, and what's next, so everyone works towards the same goals. Update it when a phase moves.

## Where we are (2026-11-21)

- **Code: done.** Every game function (17,105) and every RenderWare function (1,540) is compiled from `src/` and
  byte-matches the 1.0 compact executable. `asm/text/` holds only Aladdin's HASP4 API (77 hand-written functions, no
  source exists).
- **Libraries: done** (#2745). The C runtime, D3DX, DirectInput, libjpeg, libpng, zlib and QuickTime are linked from the
  real libraries in `deps/` and `thirdparty/`, not their disassembly. The exceptions are in
  [docs/third-party.md](docs/third-party.md).
- **Data: done** (#2746). All of `.data`, `.rdata` and `.bss` is placed from source but HASP4's data at c9e000
  (`asm/text_ha/`).
- **Two executables from one tree** (2026-11-30). The build makes the compact executable, byte for byte the
  original's, and the normal one, the same link with no SecuROM step, held to its own sha256 and to the compact exe
  outside SecuROM's slots. All their code is cl 13's: the 204 functions SecuROM re-encoded (`dual` and `equivalent`)
  are linked from `src/` too, through the SecuROM step for the compact exe only. The Steam re-release (built with VC10) is only a reference: `try-func.py --dual` compiles those
  functions with VC10 to check their logic against it ([docs/steam.md](docs/steam.md)); the build never uses VC10.
- **Real precompiled header** (`src/Game/precompiled.h`), as the original was built.

## Phase 1: finish the cleanup

The code matches; this phase is about the source being the original's, readable and honest.

1. **FAKEMATCH debt** (about 110 issues, label `cleanup`). Forms that give the bytes but that the evidence (Android's
   text, libGTASA's DWARF and line rows) doesn't back. All have been graded; what's left needs new evidence or a
   maintainer ruling. Rulings so far are in [CONTRIBUTING.md](CONTRIBUTING.md) and #3296.
2. **The last data** (#2746): mostly blocked by count-fragile functions (below) or by bytes nothing reads.
3. **Count-fragile functions.** About 19 functions follow their file's symbol count, so a header change can move them
   ([docs/decompiling.md](docs/decompiling.md#count-fragile-functions)). Every header move is paid with real Android or
   DWARF declarations (`tools/header-pool.py`, `tools/count-windows.py`); there are no pads.
4. **Names and intent**: real names from Android, libGTASA's DWARF or the SDK; otherwise fitting names marked "real name
   unknown" (#3299). Enums, defines and constants in place of numbers.
5. **Line layout** is left to an autoformatter, to be added once the cleanup settles.

## Phase 2: clean up the build

Today's build works on Linux (through wine) and Windows, but it needs Python, about 50 tools, binutils' GNU `ld` with a
generated linker script, and several post-link passes. The goal is a build that needs far less.

- Link with the original's linker, VS.NET 2002's `LINK.EXE` 7.0, in place of GNU `ld` and the generated linker script,
  reproducing the original's layout (object order, `/ORDER`, section and COMDAT placement). The original was linked this
  way, so it should be possible; it's the main research item, and the VS.NET 2002 solution (Phase 3) depends on it.
  **Findings (2026-11-21, lnk; [docs/decompiling.md](docs/decompiling.md#linking-with-link-70), `tools/link7.py`):**
  - The original is LINK 7.0's plain layout: object order, each object's COMDATs in its section table's order,
    `$`-grouped sections, `/OPT:NOREF`, `/FIXED`, and no `/ORDER`. `/ORDER` can't help: it refuses static functions,
    483 of them.
  - LINK links today's objects with the original's sections. It can't reproduce the exe yet, and what's in the way is
    the sources, which ld never needed to be in order:
    - 191 files define their functions in another order than the original's: 1,660 of 11,819 functions have to move,
      and that's count-fragile in some files.
    - About 1,400 inline copies are emitted by other files than the original's.
    - 66 names only `config/aliases/` joins. Weak externals do for 56; the 10 that pointed into the middle of another
      object's data are defined in source now (#3754, #3749).
    - RenderWare, libpng and zlib are libraries again for LINK (#3752): `tools/archives.py` builds the RW 3.6 SDK's
      split (rpworld.lib with D3DX in it, rtpng.lib with libpng and zlib, rwcore.lib with d3d9.lib's imports) and
      `link7.py` links with them and the other libraries in the original's search order. LINK pulls members by the
      names still unresolved, not by their order in the archive, so the pull order is the objects' references:
      RenderWare's and D3DX's members all come in the original's order (baclump.c in Android's order gives rwcore's),
      LIBCMT's 214 of 215.
  - The PE header and the IAT's values are the dump's, so they stay post-link passes whatever links. The SecuROM pass
    is a file rewrite that can run after LINK.
  - **How far LINK is from the matching exe, function order aside (2026-11-23, lnk4 and lnk5, #3736;
    [docs/decompiling.md](docs/decompiling.md#linking-with-link-70)):** with `--emulate-order` standing in for #3750
    and postlink.py's passes run on it, `link7.py --compare` counts each section's bytes that are at the original's
    address with its bytes, pointers aside: .text 9.1% (to 4207a0), .rdata 15.2% (to 859f2c), .data 73.0% (to
    8d21f8), and `_rwcseg`, `_TEXT_HA`, `_rwdseg` and `.rsrc` all of theirs; the sections start where the
    original's do. 2 IAT slots of 55 are left out of the dump's order. What's left is what the inputs have or lack,
    not anything found of LINK's own: inlines cl writes out that the original's units never called (19, 0x210 bytes,
    #3901), inline copies kept from another object (7), asm/'s data inside an object's run, and AEPCTrackLoader.cpp's
    ReadTrackHeader held to the end of its unit (the IAT's last 2 slots).
  - **End to end (2026-11-24, lnk7, #3736; [docs/decompiling.md](docs/decompiling.md#linking-with-link-70)):** with
    function order and the two copies the original lacks emulated (`--emulate-order --emulate-copies`), the whole
    file after every one of postlink.py's passes has the original's length, headers, `.rdata`, `.data` and EH tables
    (pointers aside), and its IAT, delay-load and SecuROM passes all apply. What's left before `link7.py` can replace
    GNU ld: the function order (#3750), `ScaleAllForced` (#2781) and `rwD3D9RasterGetTopRaster` (#2892), 2 bytes
    between LIBCMT's strupr.obj and mbtoupr.obj (8370ce) that move the funclets and initialisers 0x10 (since pad,
    link7.py links a copy of LIBCMT with mbtoupr.obj's `.text` 4-aligned, which gives them), fluff.cpp's 8
    unread `.bss` bytes and event.cpp's `.bss`. The link mode is `link7.py --matching` (lnk8: the
    real objects, postlink.py's passes, both exes held to their sha256); ld stays build.py's link until it matches.
  - **Switching build.py to LINK 7.0 (fin, 2026-11-24, #3736): the plan.** The default stays GNU ld until the
    maintainer switches it.
    1. *Before:* `link7.py --matching` has to print `matches`. Left: the function order (#3750), `ScaleAllForced`
       (#2781) and `rwD3D9RasterGetTopRaster` (#2892), LIBCMT's 2 bytes at 8370ce. event.cpp's `.bss` comes from
       source since event.cpp is the unit that makes the precompiled header (`/Yc`, maintainer 2026-11-24, yc;
       docs/decompiling.md#linking-with-link-70).
    2. *No ld for the layout.* link7.py reads ld's map (build/obj/gta_sa.map) for two things only: the objects'
       order, with which library members are linked, and for the names only config/aliases/ joins, the address the
       script sends each to and the names defined there. build.py's script (build/gta_sa.ld, written before ld
       runs) has both: every input section in order, each `__placed_` name where `.` is, every alias, and asm/'s
       objects at their files' addresses. `link7.script_reference` reads them from it (`build.py --link7`).
    3. *build.py:* `--link7` (off by default) does everything as now up to the script, then links with
       `link7.link()` instead of ld and runs postlink.py's passes on LINK's exe and map (with build/src for the
       SecuROM pass's objects), for both exes, as `link7.py --matching` does, and compares them with their sha256.
       Switching is making it the default: `LINK7_BY_DEFAULT = True` in build.py (sw), which ide.py follows;
       `--ld` links with ld then. **Done (lk5, 2026-12-03, #4477)**, once `link7.py --matching` matched with no
       order but the sources' (#4475). The normal exe is LINK's own link since, with no pass and no sha256
       (the user's ruling of 2026-12-02, #4822).
    4. ~~*The tools that read ld's map*~~ (sw): `build.py --link7` writes build/obj/gta_sa.map itself, the
       script's layout as ld's map has it (`link7.write_layout`, from the script and its objects), so try-func.py,
       check-relocation.py, bss-order.py, data-coverage.py, link7.py and ide.py read the same file after either
       link, unchanged. On one build, every map reader of tools/ gets the same from it as from ld's map, but for
       ld's 17 own names (`__image_base__` ...) and its 10 empty `COMMON` rows; the tools' outputs are the same.
    5. ~~*NonMatching*~~ (sw): `build.py --nonmatching --link7` is `link7.py --nonmatching`'s link
       (build/link7/gta_sa_nonmatching.exe), its object order from the matching build's layout map, which the
       non-matching link doesn't overwrite, so a matching build (of either link) comes first. At the switch,
       `link7.py --nonmatching --check` needs ld's non-matching exe (`build.py --nonmatching --ld`), or goes.
    6. *Linux and wine, Windows:* LINK.EXE runs as cl and LIB do (`vc7.run`): under wine on Linux, natively on
       Windows. Nothing new is needed; MSYS2's binutils on Windows aren't once the non-matching link is LINK's too
       (docs/decompiling.md's "On Windows, without devenv", ide.py's `LINKER` check).
    7. *CI:* the public deps zip (package-deps.py) has deps/vc7/BIN (LINK.EXE, MSPDB70.DLL, MSOBJ10.DLL),
       deps/vc7/LIB, the Platform SDK's and DirectX 9's libraries, the QuickTime SDK and the WMF SDK, which is all
       link7.py links with. verify.yml's and report.yml's steps don't change (`build.py`, `try-func.py --all`,
       `build.py --nonmatching --link-only`). Until the switch, report.yml runs `build.py --nonmatching --link7`
       and `build.py --link-only --link7` on main after the report, allowed to fail (sw); they go at the switch.
       nix/ci-shell.nix keeps binutils: check-relocation.py's moved link and securom.py's trial
       links are ld's still (they link through build.py's `link_with_ld`, which `LINK7` doesn't change).
    8. *IDE projects:* the NMake projects run build.py through ide.py, so they follow its default: with
       `LINK7_BY_DEFAULT`, ide.py's NonMatching is `build.py --nonmatching` alone and needs no GNU ld (sw).
       ide/vs2002's gtasa project's Matching becomes its native link, as Phase 3 says, with postlink.py as the
       post-build step. gen-ide.py writes those; check-build-tools.py needs nothing new, as link7.py is one of the
       build's tools already. **Ready (ide2, 2026-11-25):** that link is ide/vs2002's MatchingLink7 configuration
       now, and gen-ide.py reads `LINK7_BY_DEFAULT`: with it True, it writes MatchingLink7 as Matching and drops
       build.py's Matching from the solution, so the switch is the constant and `gen-ide.py` run again in its pull
       request (Phase 3).
  - The non-matching configuration links with LINK: `tools/link7.py --nonmatching` (plain object order, nothing
    placed, no SecuROM pass, no unresolved names), and `--check` compares it with ld's non-matching exe (#3749): every
    input section the same but for pointers that moved, which is a check before each pull request (#3757).
  - **GNU ld retired (lk6, 2026-12-03, #4478).** securom.py's trial and check-relocation.py's moved link are LINK's
    (`link7.link_response(name=...)`, the moved one with a padding object after each object of the response file);
    `build.py --ld`, `link7.py --nonmatching --check` (the comparison with ld's non-matching exe), postlink.py's
    `--normal` check and ld's map readers went, and so did binutils from devenv.nix, nix/ci-shell.nix and README's
    toolchain. `link7.py --check-response` is the gate in their place. asm/'s four files of the linker's own bytes
    (858380, 884c39, 88df44, 8a5a4c) are rooms of build.py's script (`LINKER_WRITTEN`). The script itself stays, with
    thunks.py's thunks and imports.py's tables in it, for its layout's map (build/obj/gta_sa.map), which try-func.py,
    linksymbols.py and link7.py read: reading LINK's own /MAP instead is the next step (#4869).
  - **The script gone (lk10, 2026-12-03, #4869).** The tools read LINK's own map (build/link7/gta_sa.map,
    linkmap.py), the non-matching link and modernlink.py take link/gta_sa.rsp's order, and `link7.py
    --check-response` derives that order from config/ alone: the response file is the order's source of truth, config/
    its check. build.py writes no script or layout map, thunks.py and imports.py write no objects, link7.py's
    measurement mode and the five data tools that placed asm/'s data for the script are gone.
- Reduce the post-link passes (the SecuROM step, the import table) to what an IDE can run as a post-build step.
  **Done as one step (2026-11-23, #3737; [ide/README.md](ide/README.md#the-post-build-step)):** `tools/postlink.py
  IN_EXE MAP OUT_EXE [--normal COMPACT_EXE]` runs the passes in order on any linked exe and its map, ld's or LINK's:
  the dump's IAT (`tools/iat.py`), the SecuROM pass, the game's headers, and the file's end. `build.py` calls it, and
  one link gives both exes, the compact one and the normal one (`--normal`, no SecuROM pass; until 2026-11-30 the
  patched one). On LINK's output (`link7.py`,
  plain) today:
  - The SecuROM pass rewrites all 204 functions where LINK put them (185 elsewhere than the original's address),
    sizing cl's code from the objects. 41 slots come out as the compact exe's bytes, where none were before the pass.
  - The header pass applies, but the game's headers describe another layout: LINK's sections start 0x1000 later than the original's from `_rwcseg` on, 0x3000 from `.data`.
  - The IAT pass refuses the link: KERNEL32's imports and USER32's (55 slots) come in another order than the
    original's. A DLL's IAT is in the order LINK pulls its import members, so that follows the objects' references, as
    the library members' order does.
  What's left needs LINK to match first.
- Keep `tools/build.py` as the reference build and the checker until the new build matches on its own.
- Separate the tools that are only for decompiling (try-func, data-rows, data-map, …) from the ones the build needs.
  **Done (2026-11-23, #3738; [tools/README.md](tools/README.md)):** the build needs 16 of the 64 files of `tools/`
  (build.py, link7.py, ide.py, gen-ide.py, postlink.py, iat.py, the SecuROM pass's two, fix-pe-header.py, imports.py,
  thunks.py, libraries.py, libsource.py, archives.py, coff.py, vc7.py), traced and read. They stay where they are,
  listed as tools/README.md's first group, and `tools/check-build-tools.py` fails if one imports or runs any other.

## Phase 3: IDE project files

Anyone should be able to build a matching executable from their IDE (decided 2026-11-21):

- **VS.NET 2002: a native solution.** The game, RenderWare (as a static library) and the libraries as projects, compiled
  by cl 13 and linked by VS.NET 2002's own `LINK.EXE` 7.0, as the original was, with the SecuROM step as a post-build
  step. It may assume VS.NET 2002 is installed on the machine. This depends on Phase 2's linker work.
  **NonMatching written (2026-11-23, #3739; [ide/README.md](ide/README.md#vsnet-2002-vs2002-3739)), not yet tried in
  VS.NET 2002:** `ide/vs2002/gtasa.sln` (formats 7.00) with `game` (a static library VS.NET 2002's cl 13 compiles
  with build.py's flags and precompiled header), `renderware` (VC6 from `deps/` as a custom build step per file) and
  `gtasa`, a Makefile project whose NonMatching links their objects with LINK 7.0 by `link7.py --nonmatching
  --compiled`. Its **Matching is temporary**: it runs the matching build (`build.py`, GNU ld) until LINK 7.0 links
  the matching exe (#3736), when it becomes the game's and RenderWare's Matching compiles and a native link.
  **The native matching build written (2026-11-25, ide2, #3739; [ide/README.md](ide/README.md#vsnet-2002-vs2002-3739)),
  not yet tried in VS.NET 2002:** the MatchingLink7 configuration compiles game and renderware without `NONMATCHING`
  and has gtasa (a Utility project) link their objects with LINK 7.0 exactly as `link7.py --matching` links build.py's
  (`link7.py --matching --compiled DIR --only-link`, its custom build step), then postlink.py's passes and the two
  sha256 checks (`--only-passes`, its post-build step). Played under wine, it gives `link7.py --matching`'s two exes
  byte for byte. It's the solution's Matching once `LINK7_BY_DEFAULT` is True (gen-ide.py reads it). The link stays
  link7.py's and not a `VCLinkerTool`: VS.NET 2002 passes LINK a response file of its own, LINK 7.0 reads no response
  file named in another, and LINK's inputs (asm/'s objects and the weak externals among cl's, in the original's
  order) change as functions match, so the project file can't list them.
  **Its own tools only (2026-12-03, lk12, #4821; [ide/README.md](ide/README.md#vsnet-2002-vs2002-3739)), not yet tried
  in VS.NET 2002:** the response files are checked in now, so gtasa's custom build step is `LINK.EXE @link\gta_sa.rsp`
  in `build\link7` and renderware's is LIB of each `link\lib\*.rsp`; game and a new libjpeg project write their
  objects where the response file names them, renderware's and gtasa's files' custom build steps run VC6, ML and RC,
  and the post-build event runs the `postlink` project's patcher and the SecuROM pass (`securom.py --apply` then; the
  `securom` project's C program, with capstone's C library, since sec1's #4822 work: no Python). No link7.py, ide.py
  or build.py. Played under wine from an empty `build\`, it gives the compact exe.
- **VS2005, VS2010 and VS2025: NMake (Makefile) projects.** Build, rebuild and clean call the matching build, and its
  errors show in the IDE. They need no installed old compilers or complex setup: they use the portable copies of cl 13,
  VC6 and ML 7 in `deps/`, as the build does today. **Written (2026-11-23, #3740; [ide/README.md](ide/README.md)),
  not yet tried on Windows:** `ide/vs2005/`, `ide/vs2010/` and `ide/vs2025/` (2012 and later), written by
  `tools/gen-ide.py` from the file list, running `ide/ide.cmd` → `tools/ide.py`. They still need GNU ld (MSYS2's)
  besides Python and `deps/`, and NonMatching needs a Matching build's map first, until LINK 7.0 links on its own.
  **VS2005's Matching runs the original tools itself (2026-12-03, lk13, #4821;
  [ide/README.md](ide/README.md#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821)):** matching.targets'
  commands as custom build steps (every compile a file's, LIB and LINK steps on link/'s response files), then the
  patcher and the SecuROM pass (C since sec1, #4822) as gtasa's post-build event; no ide.cmd, ide.py or build.py
  (both retired). Built
  with VS2005's VCBuild 8 on Windows 11 from an empty `build\`: the compact exe.
- **A non-matching build in every IDE from the start**, so modders can use the code right away. Every project has a
  `Matching` and a `NonMatching` configuration. `NonMatching` builds the same source without requiring the bytes to
  match: the game is relocatable (`tools/check-relocation.py` proves it), so code can grow, shrink or change and the
  rest still links and runs. Later, newer IDEs can also offer a non-matching build with their own modern compiler, for
  native debugging.
  **First step (2026-11-23, #3741; [ide/README.md](ide/README.md#a-modern-compiler-3741)):** `tools/modern.py`
  compiles all 467 game and RenderWare files with clang 21 for Windows x86 against deps/'s headers (385 did before the
  fixes), with nothing VC7's LIBCMT lacks; nothing links them yet.
- **Configurations (the user, 2026-11-30):** **Compact**, the SecuROM-matching build (the compact exe, its only
  configuration), and **Normal**, with no SecuROM pass: **NormalMatching** (held to its own sha256, so nothing changes
  it unseen) and **NormalX32** (the non-matching build, which was NonMatching). In VS.NET 2002 the native links are
  CompactLink7 and NormalMatchingLink7 until `LINK7_BY_DEFAULT`. **Normal x64 is for later**: a 64-bit build with a
  modern compiler, which has no configuration or code yet (#4421 says what it would take).

**Linux port (separate):** a native Linux x32 build with CMake, outside these phases and the IDE solutions; plan and
status in [docs/linux-port.md](docs/linux-port.md) (#4427).

The matching build will always need the original compilers: cl 13.00.9466 (game), VC6 SP5 with the Processor Pack
(RenderWare) and ML 7 (the SecuROM slots). VC10 is only for checking `dual` functions against the Steam exe, not for
building. They're in `deps/`
(`tools/package-deps.py`), never in the repository, and neither are the game's files.

## Ground rules that don't change

- Code and data come only from the Android decompilation and its IDA database, or from reversing this binary.
- Every change keeps the build matching: `tools/build.py` ends in `matches` for both executables.
- See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/workflow.md](docs/workflow.md).
