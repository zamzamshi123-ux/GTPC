# capstone 5.0.9 (vendored)

The SecuROM pass, `tools/securom/securom.c` (#4822, the user's option 2 of 2026-12-03), disassembles cl's code with
capstone's C library, as `tools/securom.py` does with Python's capstone 5.0.9 (the Python binding's own release). It
isn't in any exe of the game: cl 13 builds it from `deps/` into `capstone.lib`, which the pass links
(`tools/postlink.py`'s `build_securom`, `ide/matching.targets`' `GtasaSecurom`, vs2005's step on `securom.c`, VS.NET
2002's `capstone` project). See `docs/third-party.md`.

- **Upstream:** <https://github.com/capstone-engine/capstone/releases/download/5.0.9/capstone-5.0.9.tar.xz> (the
  release of 28 May 2026 on capstone's GitHub), sha256
  `1b70351879f6998998ebcbe09bd5f3c5e27127e985af14722cbe52c11c35178e`, as the release's own `.sha256` file gives it.
- **Our changes:** none in this folder; the files are byte for byte upstream's. cl 13 (VS.NET 2002's C compiler) is
  C89 without `long long`, so `../patches/capstone-5.0.9/` has what it needs, which `tools/libsource.py` applies into
  the checked-in copy `../prepared/capstone-5.0.9/` that the build compiles:
  - `platform.h.patch`: `int64_t` and `uint64_t` as `__int64` (cl 13 has no `long long`), and `I64` as the 64-bit
    printf length (`PRIx64` and the like: cl 13's C runtime has no `ll`), which the printer's numbers go through;
  - `x86.h.patch`, `X86Disassembler.c.patch`, `X86IntelInstPrinter.c.patch`, `X86Mapping.c.patch`: the 64-bit
    constants without `ULL`/`LL`, as `(uint64_t)` casts or `i64`/`ui64` suffixes, the same values;
  - `cs.c.patch`, `MCInst.c.patch`, `Mapping.c.patch`, `utils.c.patch`: declarations moved to the start of their
    block (C89), a declaration and its assignment split where a statement came first, and the loop counters
    declared before `for`;
  - `stdint.h`, ours: the `<stdint.h>` that `tms320c64x.h`, `tricore.h` and `riscv.h` include, which cl 13 hasn't;
    it includes `capstone/platform.h`, which has the types for MSVC before 2010.
  The build defines `inline=__inline` and `vsnprintf=_vsnprintf` for cl 13's C, and capstone's own configuration for
  an x86-only library (`CAPSTONE_HAS_X86`, `CAPSTONE_USE_SYS_DYN_MEM`, `CAPSTONE_X86_ATT_DISABLE`), as its MSVC
  project has those switches (`postlink.CAPSTONE_CL_FLAGS`).
- **Taken:** what that x86 build compiles and includes (`gcc -MM` of its 13 sources with those definitions): the
  sources (`cs.c`, `MCInst.c`, `MCInstrDesc.c`, `MCRegisterInfo.c`, `Mapping.c`, `SStream.c`, `utils.c`, and
  `arch/X86/`'s `X86Disassembler.c`, `X86DisassemblerDecoder.c`, `X86IntelInstPrinter.c`, `X86InstPrinterCommon.c`,
  `X86Mapping.c`, `X86Module.c`), their headers and `.inc` tables, `include/capstone/` (capstone.h includes every
  architecture's header), each architecture's `*Module.h` (cs.c includes them all), `LICENSE.TXT` and
  `LICENSE_LLVM.TXT`. The prepared copy has the `.c` and `.h` files; the `.inc` tables are compiled from here.
- **Left out:** the other architectures' code, the AT&T printer and the reduced (`CAPSTONE_X86_REDUCE`) tables, the
  bindings, `cstool`, the tests and suites, the build systems (`CMakeLists.txt`, `Makefile`, `msvc/`, `xcode/`, ...)
  and the documentation.
- **Licence:** BSD-3-Clause (`LICENSE.TXT`); the parts derived from LLVM under LLVM's licence (`LICENSE_LLVM.TXT`).

**The same as Python's capstone, checked:** over the compact exe's whole code, 0x401000 to 0x856c9a, decoded linearly
(1,532,439 instructions), this build and Python's capstone 5.0.9 give the same instructions, sizes, operands and
text for every one, as securom.py's `masm()` spells it (journal 2026-12-03, sec1). capstone 4.0.2, which builds with
cl 13 with fewer changes, doesn't: it prints `rep stosw` as `rep stosd`, and `fnstsw`, `comiss` and `punpckldq`
with the wrong operand size, among 249 differences.

`tools/vendor-thirdparty.py` re-creates this directory from the tarball and diffs it.
