# 2026-11-16: lib9, D3DX's data placed from d3dx9.lib (#2745)

**Done:** D3DX's data sections are placed from d3dx9.lib's members, as its code is, and left asm/: 1,013 sections,
95,304 bytes (`.rdata` 55,360, `.data` 30,772, `.bss` 9,172) in 5 runs. `d3dx9-references.csv` went from 1,130 rows
to 235. This builds on the QuickTime, libjpeg, libpng and zlib entry of the same day.

| Run | Sections | What |
|---|---|---|
| `.rdata` 875410-882c00 | 876 | the shader assembler's and compiler's tables and strings, vtables, constants |
| `.rdata` 8a1dd8-8a1e28 | 1 | cpudetect.obj's exception table (`.xdata$x`), among the game's |
| `.data` 8d7490-8dd0cc | 8 | `g_D3DXFastTable`, the parsers' tables, the semantic string tables |
| `.data` 8dd0e0-8decd8 | 120 | `_invSqrtTab`, the SSE and 3DNow! constants |
| `.bss` c94c80-c97054 | 8 | the preprocessor's, assembler's and parser's state |

- **Kept in asm:** 8dd0cc-8dd0e0, 20 bytes between cvsprogram.obj's `_x_rgszSemanticString` and d3dxmathx86.obj's
  `_invSqrtTab`: five pointers to D3DX's semantic strings ("UNKNOWN", "COLOR", "POSITION", "PSIZE", "VOID"). No
  section of any of d3dx9.lib's members has those bytes, relocations masked, so the exe's D3DX isn't quite the SDK's
  there, and it stays the asm's, a file of its own between the two runs.
- **References left:** 114 strings and 37 constants the linker kept another object's copy of, among the game's data
  (the small ones from 858624 to 872aa8), the CRT's functions and data, 29 `??_E` vector deleting destructors, and the
  rest of what was there before.

**Learned:**

- `tools/library-data.py --runs`, given whole sections, prints the runs the sections it finds make. The relocations
  of what's placed find most of D3DX's sections: the opcode tables point at the strings, and each COMDAT copy of a
  name gets the address any member's relocation gives. What nothing points at (cpsprogram.obj's 12-byte table at
  881668) is then found by its bytes in the holes left between, where it's there once.
- The SSE constants are 16- and 64-byte aligned, so the padding before a section can be up to its alignment, not
  only 16 bytes (8de4d0-8de500 before `AMDSSE_two`, 8deb60-8deb80 before amdmath.obj's `PMOne`).
- The linker folded identical functions: each class's `??_E` (vector deleting destructor) has the same code as its
  `??_G`, and the vtables point at the one `??_G` placed. The `??_E` symbol has a function definition record, so
  `libraries.ready` now keeps that record, emptied, when it makes such a symbol an undefined one (removing it would
  shift the symbol table).
- The exe has "GenuineIntel" and "AuthenticAMD" twice: D3DX's at 87ae44 and 881d40, and the game's at 8e27f0 and
  8e273c, which `config/aliases/` names `??_C@_0N@BDDFKIGD@GenuineIntel?$AA@` and so on. The script's assignment wins
  over the placed section's definition, so `libraries.ready` makes a placed data section's external of an aliased
  name the member's own, and other members reach it through the references.
- An asm line `dd offset aD3d9_dll-0400000h` (the delay-load tables' image-relative addresses) has to be read as the
  name and an addend when a cut file's externs are written.

**Next:** the C runtime's data, once lib5 places its code.
