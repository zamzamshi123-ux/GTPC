# 2026-11-16: lib5, DELAYIMP.LIB and LIBCPMT.LIB linked, and the C runtime done as far as it goes (#2745)

**Done:** the C runtime's last 36 functions that can be linked from a library leave asm/, and two import thunks. Of
`Libraries/C runtime`'s 743 rows, 733 are now linked from VS.NET 2002's libraries in `deps/vc7/LIB`: LIBCMT 698,
DELAYIMP 23, LIBCPMT 12. With the two thunks, 735 have left asm/.

- **DELAYIMP.LIB:** `release/delayhlp.obj`, all 23 of its sections the exe has, 820cb0-821195, `__delayLoadHelper2@8`
  (`sub_820dbd`, which lib1's delay-load thunks call) among them. Its seven `PFromRva` instantiations (820d52-820d94,
  11 bytes each, the same bytes) go in the member's order. Its three hooks and list head are the asm's (`unk_c9abe0`-
  `unk_c9abe8`). `___ImageBase`, which `delayhlp.obj` reads for its RVAs, is ld's own for a PE link, so it has no row.
- **LIBCPMT.LIB:** `newop.obj`'s `operator new` (82119a), `string.obj`'s `_Xran` and `_Xlen` with `out_of_range`'s
  constructors and destructors, and `nomemory.obj`'s `bad_alloc` and `_Nomemory`. `_Xran`'s and `_Xlen`'s funclets are
  sections of their own (`.text$x`) that the linker put at 848eec and 848efe; they're placed there, and their tables
  stay the asm's (`_eh_funcinfo_8211fd`, `_eh_funcinfo_821255`).
- **LIBCMT.LIB:** `new2.obj`'s `operator new[]` (821195, `jmp` to `operator new`), now that `operator new` is placed,
  and `fpinit.obj`'s one-byte `__fpclear` (82134e) at the end of `_Nomemory`'s file.
- `config/import-thunks.csv`: `GetCurrentDirectoryA` and `SetCurrentDirectoryA` (837156, 83715c), the linker's thunks
  that functions.csv files under the C runtime, made by thunks.py as lib1's are.
- Compiled code calls `operator new` as `??2@YAPAXI@Z` with two labels (`_Znwj` in 48 files, `_Znaj` in one, an array
  `new` without `<new>`), so the script doesn't define that name and LIBCPMT's `operator new` keeps it.

**Left in asm (C runtime):** 8 rows, by group.

- 823010 (`type_info::before`) and 82514c (`_strdup`): their files run on into code whose bytes other members share and
  nothing tells apart (`type_info::operator=`'s `mov eax, ecx / ret 4`; a `mov eax, [x] / ret` getter that nine members'
  getters match), so the files can't be replaced whole.
- 836a53, 836ace, 836ad6 (`setmode.obj`): IDA's last row runs on into two of the linker's import thunks
  (`InterlockedExchange`, `RaiseException`), and thunks.py only places a thunk at a file's start.
- 836afc and 836b38: the linker's import thunks, 10 and 48 to a row; the rows would have to be split first.
- 856c90: `nomemory.obj`'s `_$E2` (the atexit destructor of `_Nomemory`'s static `bad_alloc`, 10 bytes) in IDA's last
  row of `.text`, which runs on through the section's 870 bytes of zeros.

**Gates** (this tree): `build.py` ends in `matches`; `build/gta_sa_original.exe` is `23343eaae1b8ec10...`;
`build.py --nonmatching --link-only` prints `built`; `try-func.py --all` ends in `0 failed`.

**Next:** the thunk rows (split 836afc's and 836b38's, and let a library slot run on into thunks), which would take
`setmode.obj` too.
