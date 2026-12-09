# tools/

Every tool is run from the repository's root as `python3 tools/<name>`. Only the first group is needed to build the
game: the rest are for getting the toolchain, for decompiling and checking, and for the project's upkeep (#3738).

`tools/check-build-tools.py` checks that every file here is in one group below, and that no tool of "The build" imports
or runs a tool outside it (`--list` prints that group), so the build keeps needing only these. Run it after adding a
tool, or an import or a run between tools.

## The build

What `build.py`, `link7.py` and the IDE projects in `ide/` run, and everything those import or run in turn. Besides
these it needs Python 3.8 or later, and `deps/` (and wine off Windows). The IDE projects' Matching runs none of these
Python tools: only the two C programs below, which it builds itself (#4822).

| Tool | What it does |
|---|---|
| `build.py` | The build: compiles `src/`, assembles what's left of `asm/`, links with LINK 7.0 from `link/gta_sa.rsp`, checks the compact exe and writes the normal one, LINK's own link (`--nonmatching`, `--link-only`, `--compact`) |
| `link7.py` | Links from `link/gta_sa.rsp` with VS.NET 2002's LINK 7.0 (`--matching`, `--nonmatching`) |
| `gen-ide.py` | Writes the other IDE projects in `ide/` from the canonical ones, `ide/vs2025/` (`--check`, which also checks those against `src/`) |
| `project.py` | Reads the canonical projects, `ide/vs2025/*.vcxproj`: every unit, its compiler, flags and precompiled header (`--units`) |
| `postlink.py` | The post-build step on the linked exe: builds and runs the patcher (`tools/postlink/postlink.c`, cl 13: the IAT, the delay-load names' padding, the debug records, the game's headers, the file's end, from `tools/postlink/`'s hand-kept data), then builds and runs the SecuROM pass (`tools/securom/securom.c`, cl 13, linked with capstone's C library from `thirdparty/capstone-5.0.9`) |
| `securom.py` | SecuROM's re-encoding of the functions it rewrote, applied to cl's code; writes `tools/securom/securom.csv` and `asm/securom/`, which the build's C pass (`tools/securom/securom.c`) reads; `--check-tool` holds that pass to this one byte for byte; its own pass is check-relocation.py's for a moved link. Needs `capstone` (imported only when it disassembles) |
| `securom_bytes.py` | SecuROM's own bytes in those functions' slots, from `asm/securom/` |
| `libraries.py` | Where the original has each library's code and data (`tools/libraries/`: `libraries.csv`, each library's path and sha256, and a csv of each library's functions and data), and the library files in `deps/` |
| `libsource.py` | zlib, libpng and libjpeg compiled from their releases in `thirdparty/`; writes the patched copies in `thirdparty/prepared/` (`--check`), capstone's for the SecuROM pass too |
| `archives.py` | RenderWare's libraries as LIB.EXE archives, for LINK 7.0 |
| `coff.py` | Reads COFF objects |
| `vc7.py` | Runs the compilers in `deps/` (natively on Windows, through wine elsewhere) |
| `modern.py` | Compiles `src/` with a modern clang for Windows, against `deps/`'s headers, and reports what each file gives; `--link` links the clang-built non-matching exe (#3741, #4684, [ide/README.md](../ide/README.md#a-modern-compiler-3741)) |
| `modernlink.py` | `modern.py --link`'s link: the non-matching objects in `link/gta_sa.rsp`'s order, the libraries and resources, linked by lld-link (#4684) |
| `modernx64.py` | `modern.py --link --x64`'s build: ide/vs2025's Normal x64 units compiled by clang against MSVC's and the Windows SDK's headers and linked by lld-link with their x64 libraries and the renderers, into `build/modern-x64-link/gta_sa.exe` (#4835) |
| `modernrender.py` | `modernlink.py`'s and `modernx64.py`'s renderers: RWMBR's OpenGL and Vulkan sets compiled for i686 or x86-64 Windows beside PC's D3D9 driver, their shared names prefixed per set and dispatched through a generated table (#4688, #4724) |
| `vkspirv.py` | `modernrender.py`'s SPIR-V table for the Vulkan renderer, compiled on the host with glslc for every shader flag set the port can ask for (`reachable()`, #4728) and those `port/windows/renderer/vulkan-shaders.txt` adds (`--merge`, `--check` with the port's shader logs, #4724), packed |
| `linkmap.py` | Reads LINK 7.0's own map of a link (`build/link7/gta_sa.map`), whose names and addresses the tools read (#4869) |
| `placed.py` | What the matching link placed from `src/`'s objects: each function's address and slot, each data section's address, from LINK's map, its PDB's section contributions and build.py's objects (#4886: it replaced `config/matched/` and `config/data/`) |
| `linksymbols.py` | Each build's symbols file next to its exe, `address name` lines from its own map or ELF (`build/gta_sa.symbols.txt`, `build/link7/gta_sa_nonmatching.symbols.txt`, `build/modern/gta_sa.symbols.txt`, the Linux port's `gta_sa.symbols.txt`), run by `build.py`, `link7.py --nonmatching`, `modern.py --link` and the port's CMake (#4750) |
| `export-symbols.py` | Writes the functions' and data's names, by address, for IDA, Ghidra or x64dbg, from the matching build's link (`build/gta_sa.symbols.config.txt`; `--format`, `--demangle`); `linksymbols.py` uses its names and its check for the matching build |

## Getting the toolchain

| Tool | What it does |
|---|---|
| `fetch-deps.py` | Downloads what `deps/` is made from, from each piece's original or archived download, and checks its sha256 (no game file); Windows too |
| `fetch-deps.sh` | Runs `fetch-deps.py` |
| `extract-deps.sh` | Unpacks it in place (bash: on Windows, from MSYS2) |
| `extract-psdk.py` | Rebuilds VC7's PlatformSDK from VS_SETUP.MSI (`extract-deps.sh`) |
| `mdf-to-iso.py` | Turns VC6's CD image into an ISO (`extract-deps.sh`) |
| `crt-library.py` | Writes `deps/vc7/LIB/crt/LIBCMT.LIB`, VC7's LIBCMT with mbtoupr.obj's `.text` 4-aligned as the original's, which LINK 7.0 links with (`extract-deps.sh` runs it; the zip has it; `--check`, #4818) |
| `package-deps.py` | Packs `deps/`'s toolchain into the public zip (README.md, way (a)), which the pipelines download too |
| `deps-zip.sha256` | The public zip's sha256, which README.md's "Getting started" and the pipelines check the download against and key it by; `package-deps.py` writes it |

## Decompiling and checking

| Tool | What it does |
|---|---|
| `try-func.py` | Compiles a source file and compares the functions the matching link places from it with the original's; `--equivalent`, `--dual` (rows of `tools/securom/securom.csv`), `--all` |
| `dual.py` | Compares a function SecuROM rewrote against the Steam exe's, with VC10 |
| `vc10.py` | Runs VC10, for `dual.py` only |
| `check-relocation.py` | Proves the game can move: links it by LINK with padding between its objects and compares |
| `check-defaults.py` | Lints `src/`'s default arguments against Android's |
| `check-build-tools.py` | Checks this file's groups (above) |
| `verify-cache.py` | Checks the compile cache against fresh compiles |
| `playtest.py` | Plays a build under wine with scripted keys (`tools/playtest/`: the default script and the ALSA settings) |
| `logging-cl.py` | Runs cl with a logging C2.DLL: the inliner's decisions and the block frequencies |
| `patch-c2.py` | Makes that logging C2.DLL |
| `vc6-inline.py` | Replays VC6's inliner from a logging compiler's log |
| `frame-model.py` | How cl 13 packs a function's stack frame, from the logging compiler's log |
| `il-dump.py` | The symbol numbers cl's front end gives a file's symbols |
| `count-windows.py` | Maps the count-fragile functions' windows |
| `count-windows.csv` | The count-fragile functions' windows on `main`, which `count-windows.py --check` holds a change to |
| `header-pool.py` | The backed declarations count payments can use |
| `line-diff.py` | Diffs a function's DWARF line table against libGTASA.so's |
| `line-diff-fixup.py` | Makes our text of a function compile in Android's file, for `line-diff.py` |
| `line-diff-prelude.h` | `line-diff-fixup.py`'s prelude |
| `reorder.py` | Moves a file's function definitions into the original's order, for LINK 7.0 (`--hoist`: its declarations among them ahead of them first) |
| `bss-order.py` | Why a game file's `.bss` comes out in its order |
| `find-rewritten.py` | Lists the functions the crack rewrote, into `tools/securom/rewritten.csv` |
| `idb-dump.py` | Dumps an IDA database's names and cross references without IDA |
| `cheat-keys.py` | Writes `src/Game/Control/CheatKeys.h` |
| `model-ids.py` | Writes `src/Game/Core/ModelIds.h` from the game's data files |
| `vendor-thirdparty.py` | Re-creates a library of `thirdparty/` from its release, or diffs it |

## The project's upkeep

| Tool | What it does |
|---|---|
| `report.py` | The progress report for decompilati.onl (`--summary`), from `tools/report/functions.csv`: the original's functions, with their sizes and units (config/'s until #4886) |
| `post-report.py` | Sends the report from a maintainer's computer |
| `foldsymptoms.py` | Folds `docs/symptoms/` into `docs/decompiling.md` |
| `bare-literals.py` | Counts the bare numeric literals left in `src/` by #4452's categories, per directory or file (`--per-file`, `--list`), for its named constants |
