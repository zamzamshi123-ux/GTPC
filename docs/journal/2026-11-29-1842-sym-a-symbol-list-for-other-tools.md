# 2026-11-29: a symbol list for other tools

**Done**: `tools/export-symbols.py` writes `build/gta_sa.symbols.txt`, `address name` by address, for the user's request
of 2026-11-29 ("an option to export a list of symbols so other tools can use them": a plain text file, data too). On
main it lists 19,756 functions and 4,702 data (6,032 with `--literals`). `--format ghidra` (`name 0xaddress f|l`, for
`ImportSymbolsScript.py`) and `--format x64dbg` (`lbl` commands) write the other tools' forms; README.md says how to
load each, with an IDAPython one-liner.

**Decided**:
- A script, not a `build.py --export-symbols`: it reads only `config/` (matched, data, libraries, functions.csv, the rows
  the linker script is written from), so it needs no build, and kept out of build.py it can't change a build's output.
  When `build/obj/gta_sa.map` is there, every name the map lists (13,022 of them) has to be at the list's address, or
  nothing is written. ld's map lists a COFF name without its first underscore, so that's how they're compared.
- The second column is the linker's name: cl's decorated names, which IDA, Ghidra and x64dbg demangle themselves, and a
  demangled one has spaces. A C name loses cl's underscore; asm's Itanium names (Android's) get theirs back, so the tools
  read them as `_Z` names. `--demangle` adds the readable form as a third column, by the devenv's llvm-undname and
  llvm-cxxfilt (llvm-cxxfilt here doesn't read MSVC names; llvm-undname prints nothing on stdout for a name it can't
  read, so its output is taken by blocks, not by lines).
- Left out: IDA's placeholders, the asm's `eh_unwind_`/`eh_handler_`/`dummy_` names, names with a `$`, and a function's
  EH table (its data row carries the function's name). Invented names with an address in them (`CTask_870290__getId`)
  stay. String and float constants (`??_C@`, `__real@`) only with `--literals`, as they're named from their bytes.

**Learned**: checked against build/gta_sa_original.exe: all 250 `??_C@` strings whose name spells their start have that
text at their address, and the first slot of 534 of 544 named vtables is a function named in the vtable's class (the
other 10 are `_purecall` or a base's). 50 names are at more than one address: statics of the same name in different objects (`infinity`,
`rcsid`...).

**Next**: once LINK 7.0 links by default, its PDB carries all of this with types and lines.
