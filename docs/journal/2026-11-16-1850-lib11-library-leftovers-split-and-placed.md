# 2026-11-16: lib11, the C runtime's last rows, DirectInput8Create and dinput8.lib's data (#2745)

**Done:** what lib1 and lib5 left in asm/ of the C runtime and the import thunks is placed. `report.py --summary`:
C runtime 799 of 799 (it was 733 of 741, and the split adds 58 thunk rows), import thunks 160 of 160, and a new
`Libraries/dinput8` 2 of 2. Of `Libraries/`, only HASP is left in asm/.

- **823010, `type_info::before`:** the file is `typinfo.obj`'s sections 20, 23, 26 and 29 (`before`, `raw_name`, the
  copy constructor and `operator=`), back to back in the member's order, right after its sections 2-17 (822f94-
  823010), which were placed already. The tail's bytes fit other members too, but its place says it's this one: the
  same evidence lib5 went by elsewhere. Four rows in `LIBCMT.csv`, the three inner ones with no label.
- **82514c, `_strdup`:** `strdup.obj`'s `.text`, then the two getters are `setlocal.obj`'s sections 12 and 15
  (`___setlc_active_func`, `___unguarded_readlc_active_add_func`), right before its section 18 at 825183, already
  placed. `___setlc_active` and `___unguarded_readlc_active` get the asm's `unk_c9c40c` and `unk_c9c410`.
- **836a53-836afc, `setmode.obj`:** `__setmode` (section 5, 0x97 bytes and 6 of fill) is one row over IDA's three, and
  `$T19854`, its scope table, is the asm's `unk_88def8`. The two thunks after it get rows of their own.
- **836afc and 836b38:** split into 58 rows of 6 bytes, one per thunk, which `import-thunks.csv` has, read from the
  exe's import table. Each is labelled by its import (`RtlUnwind`, which LIBCMT's references use, stays at 836afc).
  IDA's `TlsAlloc` and `___threadid_0` at 836b38 (that's `GetCurrentThreadId`'s thunk) were used by nothing.
- **856c90, `nomemory.obj`'s `_$E2`:** section 32 (`.text$yd`), placed with a slot of 368 bytes of zero fill, to
  `.text`'s end in the file (856e00), as the asm had it.
- **817523, `DirectInput8Create`:** its row is split into the thunk (13 bytes with its fill, a `jmp` row for
  `__imp_DirectInput8Create`), and the two data formats, which `dinput8.lib`'s `dilib5.obj` and `dilib4.obj` have
  byte for byte in their `.text` (relocations masked: the GUIDs, at the asm's `GUID_XAxis` and so on). They're placed
  from the user's `deps/dx90bsdk/sdk/Lib/dinput8.lib` (in `config/libraries.csv`, checked by its sha256) as a library
  of its own, `dinput8`.

**Decided:** split rather than teach thunks.py to place a thunk inside a row. Placing inside a row would have needed
thunks.py and build.py's script to emit a thunk where no file starts, and the slot rows would still have needed a
label per thunk. Splitting is rows in `link.txt`, `functions.csv` and `import-thunks.csv`, which the tools already
read. `gen-units.py` can't be rerun for it (it gives a different `functions.csv` today, as rows were moved by hand
since), so `functions.csv`'s rows were split in place to match `link.txt`; `gen-units.py`'s ranges have the dinput8
unit, so that a rerun files those two rows the same way.

**Fixed:** `build.py`'s script, for a slot at a section's last file: it emitted every slot after it to the end of the
address space, so `_$E2`'s pulled LIBCMT's data slots into `.text`. It now stops at the next file of any section.

**Learned (HASP):** no object under `deps/` has HASP4's code. Every code section of 5 bytes or more of the 445 `.lib`
and `.obj` files there (about 145,000 sections, the RW36, VC7, VC10, DirectX and QuickTime SDKs) was looked for in
401000-403d60 with its relocations masked; the one hit is 11 bytes of VC10's `libcmt.lib` in the middle of
`sub_4024C0`. It stays in asm/, recorded in `docs/third-party.md`.

**Left:** dinput8.lib's `.rdata` (its `c_dfDIMouse2` and `c_dfDIJoystick2`, 885660 and 885868, also there byte for
byte) is still the asm's data, as is the rest of the C runtime's data (lib10's).

**Gates** (this tree): `build.py` ends in `matches`; `build/gta_sa_original.exe` is `23343eaae1b8ec10...`;
`build.py --nonmatching --link-only` prints `built`; `try-func.py --all` ends in `0 failed`.
