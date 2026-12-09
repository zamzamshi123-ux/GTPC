# 2026-11-16: lib5, the C runtime linked from VS.NET 2002's LIBCMT.LIB, first half (#2745)

**Done:** 347 of the C runtime's 743 functions (820cb0-829b80) leave asm/. They're linked from the user's own
`deps/vc7/LIB/LIBCMT.LIB`, the library cl 13.00.9466 links `/MT` code with, the way lib2 linked QuickTime.

- `config/libraries/LIBCMT.csv` has 365 rows: a row per section placed (108 members), and a row for each label the rest
  of the build still calls inside one. `LIBCMT-references.csv` has 281 rows, 72 of them a member's static.
- `tools/libraries.py`: a common symbol (an uninitialised C global: `_bufin`, `__env_initialized`, `_acmdln`) is left an
  undefined one, as the asm's `.bss` has it. Before, the link gave them 0x1014 bytes of `.bss` of their own and failed
  with `_TEXT_HA overlaps .bss`. The rest of what the CRT needs was already there from lib9 (D3DX's data): labels with an
  offset, function records on an undefined name, rows with no library name.
- `tools/build.py`: a slot can start inside a file another slot covers. exsup3.obj's section starts 8 bytes before
  `__except_handler3`, at 825e9c, in the last file of 87ctran.obj's slot (`__CIexp`, 825e4c). The script only emitted
  the slots up to the next file, so `__placed_f825e9c` was never defined. It now emits them up to the next file no slot
  covers, each once.
- `report.py` counts them as imported (347 of 741 of `Libraries/C runtime`), outside the figures.
- `deps/vc7/LIB` is already in `package-deps.py`'s zip, which the pipelines unzip, and the build needs `deps/vc7` for cl
  anyway, on Windows too. The path is `vc7/LIB/LIBCMT.LIB` as the zip has it.

**Learned:**

- lib1's scan found 629 of LIBCMT's functions by their masked bytes, but masked bytes alone name many of them wrong while
  the build still matches, as every reference is pointed at whatever the asm has at its target. `_tell` fits
  `_ismbbkalnum`, the `mov eax, [x] / ret` getters fit each other's slots, `_fopen` fits `_wfopen`, `__ld12tod` fits
  `__ld12tof`. Each section kept here has something that says it's that one: one of its references that the other
  candidates don't have, going where placed code defines that name or to compiled code of that name; a reference to it
  from placed code or from its member's data (setlocal.obj's `__lc_category` table puts `___init_collate` at 830594);
  or its place, next to code of its member in the member's order
  ([symptom](../symptoms/2026-11-16-1459-library-sections-with-the-same-masked-bytes-are-told-apart-by-what-they-refer-to.md)).
- IDA's names aren't the library's: `_getenv` is on `__getenv_lk` (824046), `__unlockexit` on 833195, `_ungetc` on
  `__ungetc_lk` (83375d), `__wctype` on `__ctype`. Where the script would give one of those names to the asm's address
  while the library defines it elsewhere, the library's own references would go to the asm's: those sections wait
  until nothing left calls the asm's label by that name (`getenv.obj`'s `_getenv` and `crt0dat.obj`'s `__unlockexit`
  are for the second half, with tzset.obj and the code after 833195).
- 7 rows have no symbol of the library's: six where IDA split a function after a call that doesn't return
  (`sub_82419b` in `_free`), and exsup3.obj's 8 bytes before `__except_handler3`. 13 sections start inside one of
  functions.csv's rows, so their rows have no label (IDA took `___setfflag` and `bad_cast`'s constructors for part of
  the function before).
- Data stays the asm's. Each symbol the placed code reads outside its sections gets the asm's label at its address.
  `___lc_category` has none (IDA labelled what the CRT reads, at offsets from it), so its row is `Str1 + 136`.

**Decided:**

- The rows were made by a script in this run's scratch folder (`gen.py`, from lib1's `scan.py`), not by hand: it finds
  each code section in the C runtime's range with relocations masked, places the unique ones, then those between a
  member's placed sections in its order, then what the evidence above says, rejects what disagrees, and tiles whole
  files of asm/ with what's placed and the fill between. The second half and DELAYIMP/LIBCPMT come from the same run.
- No fallback to asm where `deps/vc7/LIB/LIBCMT.LIB` isn't there: the build stops and says so, as for QuickTime.

**Next:** LIBCMT's second half (829b80-8370d0), then DELAYIMP.LIB's `delayhlp.obj` and LIBCPMT.LIB.
