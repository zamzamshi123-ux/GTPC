# 2026-11-16: lib9, the libraries' data placed from their own objects: QuickTime, libjpeg, libpng and zlib (#2745)

**Done:** QuickTime's, libjpeg's, libpng's and zlib's data sections are placed from their objects, as their code is,
and left asm/: 306 sections, 20,132 bytes, in 9 runs. What their code read of it through `-references.csv` now
resolves by symbol, and those files went from 370 rows to 36.

| Library | Runs | Sections | Bytes | References |
|---|---|---|---|---|
| qtmlClient | `.data` 8e2a08-8e2b22, `.bss` c9abd8-c9abe0 | 14 | 292 | 21 -> 4 |
| libjpeg | `.rdata` 86b300-86b958 | 28 | 1,624 | 38 -> 9 |
| libpng | `.rdata` 8830b0-883270, `.data` 8dedf4-8e0253 and 8e02c8-8e0e40 | 228 | 8,600 | 265 -> 18 |
| zlib | `.rdata` 883270-8843d0, `.data` 8e0254-8e02c7 and 8e0e40-8e21fc | 36 | 9,616 | 46 -> 5 |

- `config/libraries/<library>-data.csv` has a row where each placed section starts and one for each label of the asm
  inside it, in `<library>.csv`'s columns: the rest of the build still calls the data by the asm's labels, and the
  script defines each as `__placed_f<slot> + offset`, as it does a function's. `libraries.read` takes both files; a
  data row has to name a section that isn't code, and one with no library symbol at its offset isn't checked by name.
- `tools/library-data.py <library> <map> <start>-<end> ...` writes them. It finds each data section of the members the
  code rows name: where the old references rows put its symbols, then where the relocations of the placed code and
  of the data found so far go (each COMDAT copy of a name counts), until nothing more turns up, and last by its bytes
  alone, relocations masked, if they're in the ranges once. Each range has to be sections and zero padding under 16
  bytes, with no label of the asm in a gap. Then it brings the references up to date, cuts the asm files at the
  ranges' ends and removes what's between, writing the rest after a range as a file of its own named as gen-asm.py
  names them, with only the externs it uses. `config/link.txt` keeps an entry where each removed range starts, as for
  library code, since the script places slots from a file's start.
- What's left in the references: the CRT (`_strncpy`, `_getenv`, `__iob`, `_sprintf`...), `CMemoryMgr`, constants and
  strings the linker kept another object's copy of (`__real@3ff0000000000000` at 85a310, among the game's;
  `__real@4020000000000000`, which libpng reads from libjpeg's run at 86b300; "1.1.3" (`a1_1_3`), which zlib reads from
  pngread.obj's copy at 8df838), and a member's own COMDAT copy of a string that another member's placed copy stands
  for (`??_C@_0O@JKHA@QuickTime?4qts?$AA@`, QTLoadLibraryUtils.obj's, is ClientToolboxAPI.obj's at 8e2a64).

**Learned:**

- The runs come out exactly. Microsoft's linker kept each library's data together, member by member, with
  the game's data around it. Every byte of the 9 runs is a section
  of the library's or that padding.
- libpng and zlib are one run in each section, as rtpng.lib is one library: libpng's `.rdata` then zlib's, and in
  `.data` libpng's strings, zlib's deflate and inflate (8e0254-8e02c7), libpng's pngrutil, then zlib's zutil and the
  rest. They're placed as four libraries' ranges that meet. No other data is among them.
- QuickTime's strings are `.data` COMDATs, not `.rdata` (writable, `c0301040`), and its two statics are `.bss`.
  A `.bss` section is placed in ld's `.bss` like any other, its slot padded with zeros.
- An object's data section never needs splitting: where two members have the same COMDAT, the exe has one copy, in
  the first member's run.

**Next:** D3DX, whose data is spread over many short runs between the game's, then the C runtime once lib5 places it.
