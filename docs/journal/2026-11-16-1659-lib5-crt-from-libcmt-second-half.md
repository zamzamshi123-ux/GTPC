# 2026-11-16: lib5, the C runtime linked from LIBCMT.LIB, second half (#2745)

**Done:** 350 more of the C runtime's functions leave asm/, 697 of its 743 in all from LIBCMT.LIB. Everything of LIBCMT
the exe has is linked from it but `new2.obj`'s `operator new[]` (821195), which waits for LIBCPMT's `operator new`, and
what's listed below.

- `config/libraries/LIBCMT.csv` has 730 rows over 218 members, `LIBCMT-references.csv` 416, 211 of them statics.
  Three have an offset: `___lc_category` (`Str1 + 136`), and `___rtc_iaa` and `___rtc_taa`, the empty `.rtc$IAA` and
  `.rtc$TAA` sections, which share their addresses with what IDA named there.
- `getenv.obj`'s `_getenv`, `crt0dat.obj`'s `__unlockexit` and `ungetc.obj`'s `_ungetc` are placed now: nothing left
  calls IDA's functions of those names (824046, 833195, 83375d, which are `__getenv_lk`, `$L20390` in mbctype.obj's
  section 16 and `__ungetc_lk`) by them, so those rows have no label, and the names are the library's.
- `input.obj`'s `__input`, the 2,732 bytes at 8290d4, is in: its `__ungetc_lk` goes to `ungetc.obj`'s.

**Left in asm (C runtime code):**

- 823010, `type_info::before`: its file runs on into `type_info::operator=` (82303e, `mov eax, ecx / ret 4`, the
  bytes of several of LIBCPMT's functions too), which nothing tells apart, so the file can't be replaced whole.
- 82514c, `_strdup`: the same, with a `mov eax, [x] / ret` getter at 825177 whose bytes nine members' getters have.
- 836a53 `_setmode`, 836ace and 836ad6 (`setmode.obj`'s `__setmode_lk` and its tail): IDA's last row runs on into two
  of the linker's import thunks (`InterlockedExchange`, `RaiseException` at 836aea), which thunks.py places only at a
  file's start.
- The linker's import thunks filed under the C runtime: 836afc (10 thunks in one row) and 836b38 (48), which would need
  their rows split first, and 837156 and 83715c (`GetCurrentDirectoryA`, `SetCurrentDirectoryA`), which go with the
  third part.

**Next:** DELAYIMP.LIB's `delayhlp.obj` and LIBCPMT.LIB, with `operator new[]`.
