# 2026-12-03: the compact exe's post-link passes as a cl-built patcher, securom.py the one Python step (#4822)

**Done** (#4822 form B, the user's of 2026-12-03): the four non-SecuROM passes on LINK's link leave Python for a small C
program, and the compact build is now LINK -> `postlink.exe` (cl 13) -> securom.py -> the compact exe.
- **The patcher**, `tools/postlink/postlink.c`: plain C, stdio only, cl 13 and LINK 7.0 from deps/ (`/O2 /W4`, cl's
  default LIBC, `/SUBSYSTEM:CONSOLE`; clean at /W4). `postlink.exe <linked.exe> <output.exe> <config folder>` runs
  the iat (the dump's values over the linker's, each slot that isn't the dump's checked to be the linker's hint/name
  entry for the same import, or its ordinal, as iat.py checks), the delay names (the table found once with its two pad
  bytes wild, written as the dump has it), the debug records (the debug directory and what its entries point to,
  zeroed), the header (config/pe-header.bin, SizeOfHeaders checked, a layout difference said) and the truncate.
- **The data**, checked in: `config/postlink/iat.txt` (223 slots: offset, the dump's value, the import as the import
  library names it, `#ordinal` or `-`) and `config/postlink/delay-names.txt` (the 0x3e-byte table in hex and its two
  `pad` offsets), with config/pe-header.bin as it was. `postlink.py --regenerate` writes them from
  config/import-tables.csv, imports-padding.csv and the import libraries (imports.py); the build never runs it.
- **The build**: `postlink.run` builds the patcher into build/postlink/ when it's missing or its source changed
  (`build_patcher`, keyed by the source's and flags' sha256), runs it (through wine on Linux, natively on Windows),
  then the SecuROM pass on its output. The SecuROM pass now runs after the header: the game's headers map the file as
  LINK's own do, the layout being the original's. `build.py` (LINK and `--ld`), `link7.py --matching` and
  `--only-passes` all go through it, and no change to build.py's code was needed.
- **The IDE**: VS.NET 2002's solution gains a `postlink` project (an Application of the one C file, Matching, /O2 /W4
  /ML, deps' headers and LIB) that gtasa depends on; it builds `build\ide\vs2002\Matching\postlink.exe`, and
  `link7.py --matching --compiled DIR --only-passes` takes DIR's `postlink.exe` when it's there. The NMake IDEs run
  build.py, which builds its own.
- **What stays Python**: securom.py (the user's ruling), and the Python passes (iat.py, fix-pe-header.py, postlink.py's
  delay_names, debug_records, truncate) as the patcher's reference: `postlink.py --check [LINK's exe]` says whether
  config/postlink/ is up to date and whether the patcher's output equals theirs byte for byte; and for measuring links
  that don't match (`--keep-going`, `link7.py --compare`'s `header=False`), where the SecuROM pass still runs before
  the header.

**Verified:** `postlink.py --check` on build/link7/gta_sa.exe: the patcher's output is the Python passes' byte for byte
(5189632 bytes). `build.py` (LINK) and `build.py --ld` (ld's link: no IAT directory, the game headers' IAT; .bss
truncated; the normal check passes) both end in `matches` with the patcher, compact sha256 23343eaa...;
`link7.py --matching` matches; `--compiled --only-passes` with a supplied `postlink.exe` matches without building one.
The VS.NET 2002 project itself is untested in the IDE (its settings are the command lines played under wine).

**Next:** lk7's NMake makefile (#4821) can run `postlink.exe` the same way (cl /O2 /W4 /c postlink.c, LINK
/SUBSYSTEM:CONSOLE), then securom.py.
