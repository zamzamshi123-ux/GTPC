# 2026-11-16: lib10, the C runtime's data placed from LIBCMT, LIBCPMT and DELAYIMP (#2745)

**Done:** the C runtime's data sections leave asm/. They're placed from VS.NET 2002's libraries, as their code is,
with `tools/library-data.py`: 501 sections, 31,474 bytes. That's the last of #2745's library data. The references
went from 441 rows to 98 (LIBCMT 419 -> 78, LIBCPMT 19 -> 20, DELAYIMP 3 -> 0). This builds on the lib5 (code) and
lib9 (data) entries of the same day.

| Library | Runs | Sections | Bytes |
|---|---|---|---|
| LIBCMT | `.rdata` 887dc0-88df44 and 88e0f0-88e24c (`.rdata$r`, `.rtc$*`); `.CRT` 8a4000-8a4008 and 8a5a10-8a5a4c; `.data` 8e2b68-8e3ebc; `.bss` c9abfc-c9b0a8 | 462 | 30,788 |
| LIBCPMT | `.rdata` 887d58-887dbf, `.rdata$r` 88dfb0-88e0f0, `.xdata$x` 8a1e28-8a1ee4, `.data` 8e2b2c-8e2b68, `.bss` c9abec-c9abfc | 36 | 674 |
| DELAYIMP | `.bss` c9abe0-c9abec (`delayhlp.obj`'s list head, `delayhk1.obj`'s and `delayhk2.obj`'s hooks) | 3 | 12 |

- **The `.CRT$X*` tables** are placed in the original's order, as each entry is a section of its own. They're at
  the start of `.data`, as the CRT merges `.CRT` into it, sorted by suffix. First come `crt0init.obj`'s `__xc_a`
  (8a4000) and `seccook.obj`'s `.CRT$XCAA` entry (`___security_init_cookie`). Then the game's 1,666 `.CRT$XCU`
  entries, which stay the asm's (8a4008-8a5a10, a file of their own). After them come `__xc_z` and `__xi_a`, the five
  `.CRT$XIC` entries (`charmax.obj`, `onexit.obj`, `_file.obj`, `cpu_disp.obj`, `mbctype.obj`), `unhandld.obj`'s
  `.CRT$XIY`, `__xi_z`, `__xp_a`, `_file.obj`'s `.CRT$XPX`, `__xp_z`, `__xt_a`, `unhandld.obj`'s `.CRT$XTB` and
  `__xt_z`. The game has only `.CRT$XCU` entries, so the CRT's are two runs, one on each side of them.
- **Kept in asm, by group:**
  - The game's copies of COMDATs that the libraries have too. These are `.xdata$x` 893528-893644 (the throw info of
    `length_error`, `exception` and `logic_error`, and an unwind table of `std::basic_string`'s, from the game's
    inline `_Xlen` in `<vector>`), and `.data` 8cbb88-8cbbdf (`??_R0` of `exception`, `logic_error` and
    `length_error`). Also the constants `__real@0000000000000000`, `__real@3ff0000000000000` and
    `__real@4000000000000000` (859ef8, 85a310, 86f990), and the other small strings and constants that `--runs` finds
    among the game's `.rdata`. They're where the game's objects put them, so they're the game's.
  - The math functions' names ("sin", "cos", "log10"...). `fpexcept.obj` and `libm_error.obj` have these strings,
    but the exe's copies are D3DX's, at 87e6c8-87e861 inside D3DX's run, so the CRT reads them through the references.
  - 88df44-88dfb0: 0x6c bytes of zeros between `strupr.obj`'s scope table and the first `.rdata$r`, which aren't a
    section of any of the three libraries.
  - The `.bss` from c9b0a8 to c9e000: the C runtime's common symbols (`__bufin`, `__acmdln`, `___piob`, the
    small-block heap's variables...). No object has a section for them: the linker puts them at the end of `.bss`,
    among RenderWare's and the game's (`_RpUVAnimMaterialGlobals`, `colorDepth`, `_Present`).
  - 8e3ebc-8e4000, after `constpow.obj`: the delay-load IAT, which the linker makes, and the game's data after it.
- **References left:** the commons above, the strings and constants just listed, and the `??_E` vector deleting
  destructors folded into the `??_G`s. Also `_WinMain@16`, `RtlUnwind`, `__strdup` (still asm), and the game's
  `??_G` and `what` of `logic_error` and `length_error`, which LIBCPMT's vtables point at (`sub_4f3d60`,
  `sub_4f4110`, `unknown_libname_1`). Last, the handler of `setmode.obj`'s scope table, `loc_836abd + 14`, as
  `_setmode` is still asm.

**Learned:**

- The link order is DELAYIMP, LIBCPMT, LIBCMT in every section. LIBCPMT's `.rdata` (887d58) comes before LIBCMT's
  (887dc0), and its `.rdata$r` (88dfb0) before LIBCMT's (88e0f0). `.data` and `.bss` have the same order.
- Some members are only data. LIBCMT has `timeset.obj` (`__tzname`, "SunMonTue..."), `crt0init.obj` (the `__xc_a`...
  markers), `days.obj`, `constpow.obj`, `nlsdata1-3.obj`, `cmiscdat.obj`, `_newmode.obj`, `ncommode.obj`,
  `txtmode.obj`, `huge.obj` and `charmax.obj`, and DELAYIMP has `delayhk1.obj` and `delayhk2.obj`. Nothing of the CRT
  needs `charmax.obj`: the game's `/J` code takes it in for `__charmax` (8e2b68), and it brings a `.CRT$XIC` entry
  for `___lconv_init`.
- lib5 put two code rows on the wrong one of two identical members. `_check_managed_app` is `wincrt0.obj`'s, not
  `crt0.obj`'s, and `__hextodec` is `input.obj`'s, not `cscanf.obj`'s. Their bytes are the same, but their members'
  data (`wincrt0.obj`'s `__aexit_rtn`, `input.obj`'s scope table) says which is linked, so `LIBCMT.csv` names those
  members now.
- IDA's `__wctype` (88c3f8) is the CRT's `__ctype`. `ctype.obj` defines a `__wctype` of its own 0x208 bytes further
  on, which its `__pwctype` points at. The script also defines the row's label `__wctype`, and its assignment wins,
  so the first link was 2 bytes off at 8e3784. `libraries.write` now keeps a placed data section's external as the
  member's own wherever a data row's label has its name, as it already did for config/aliases/'s names.

**Tools:**

- `tools/library-data.py` changes:
  - An archive's data-only members are included when they define a name the other members need, or need a name they
    define.
  - A section the references say nothing about goes where the asm has a label of its own name. These are IDA's RTTI
    names, such as `??_R4logic_error@std@@6B@`, which nothing placed points at.
  - A section made only of pointers to what's been found is searched for with those pointers filled in (the
    `.CRT$XIC` entries).
  - A COMDAT's copy is the one of the member before it in its range, else the member after's.
  - The labels the script defines (config/labels/ and the other libraries' rows) count as labels of the code, and a
    code target with no label gets the nearest code label before it.
  - `--runs --check` lists each section found.
- Four rows went into `LIBCMT-references.csv` by hand before the run, to say where each of several identical sections
  is. Two are 4 identical bytes: `throw.obj`'s `?__pMyUnhandledExceptionFilter@@3PAXA` is at 8e2bc0 and `frame.obj`'s
  `_pMyUnhandledExceptionFilter` at 8e3108, by the members' order in `.rdata` (throw.obj before stdexcpt.obj,
  frame.obj before hooks.obj). The third puts `__charmax` at `unk_8e2b68`. The fourth puts `setmode.obj`'s scope table
  (`$T19854`) at 88def8, whose bytes `crt0.obj`'s and `cscanf.obj`'s tables have too. The script dropped all four
  afterwards, as nothing needs them.

**Gates** (this tree): `build.py` ends in `matches`; `build/gta_sa_original.exe` is `23343eaae1b8ec10...`;
`try-func.py --all` ends in `0 failed`; `build.py --nonmatching --link-only` prints `built`.
