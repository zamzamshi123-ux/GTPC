# 2026-11-30: no assembly in a port build: intrinsics and RenderWare's C paths for class G (#4472)

**Done:** a `GTA_PORT` build needs no assembler and no `__asm` (class G of #4421's inventory). Each site keeps the
original's asm under `#if !defined(GTA_PORT)`, so cl 13 and VC6 see the same text and both exes keep their bytes.

- `src/RenderWare/driver/common/portcpu.h`, port-only: `_rwPortCPUID` (a leaf's four registers, and whether the
  processor has that leaf), `_rwPortGetMXCSR`/`_rwPortSetMXCSR` and `_rwPortReadTimeStamp`. MSVC's `<intrin.h>`
  (`__cpuid`, `_mm_getcsr`, `__rdtsc`); gcc's and clang's `<cpuid.h>` (`__get_cpuid`) and builtins
  (`__builtin_ia32_stmxcsr`, `__builtin_ia32_rdtsc`); zeros elsewhere (arm64). Checked with gcc and clang at -m32 and
  -m64, clang for aarch64, and modern.py's clang for x86-64 Windows.
- cpuext.c: the 13 `__asm` blocks (the EFLAGS.ID test, the brand string, the signature, the feature bits) by
  `_rwPortCPUID`, with the same results.
- d3d9device.c: no `_rwProcessorInitialize`/`Release`/`ForceSinglePrecision` (baprocfp.asm's x87 control word: the
  port's floats are SSE's); flush to zero on and off by the MXCSR intrinsics; `_rwMatrixSetMultFn(NULL)` and
  `_rwVectorSetMultFn(NULL, ...)`, which pick bamatrix.c's and bavector.c's own C multiplies, in place of x86matml.asm,
  x86matvc.asm and ssematml.c.
- ssematml.c and ssematbl.c compile to nothing under `GTA_PORT`, and skind3d9.c's node always blends with
  skind3d9generic.c's C (the non-SSE path the original takes on a processor without SSE). x86matbl.c's
  `_rpSkinIntelx86MatrixBlend` (nothing calls it) is left out.
- osw.cpp: GetCPUVendor, GetCPUFeatures, GetCPUExtendedFeatures, ReadCPUInfo and psInitialize by `_rwPortCPUID`,
  psSelectDevice's rdtsc by `_rwPortReadTimeStamp`; CheckCodeSum's code-range check (it reads the exe's own code and
  calls SecuROM's API through GetCurrentThread) is left out.
- modern.py `--x64` defines `RWINT32FROMFLOAT`, the SDK's own switch for rwplcore.h's last `__asm`, `int32fromreal`
  (an x87 `fistp` in truncating mode), whose C fallback is a cast, the same truncation. With `NOASM` (already given),
  RenderWare's headers have none left.

**Measured:** `modern.py --x64`, before: 470 files, 198 compile, 268 with warnings, 4 don't (osw.cpp 14 errors,
cpuext.c 19, x86matbl.c 19, rtpng.c 2). After: 200, 269, 1 (rtpng.c's `setjmp`, class H: VC7's SETJMP.H has no x64
`jmp_buf`). Every unit preprocessed with `--x64`'s flags has no `__asm`/`_asm` left outside clang's own `<cpuid.h>`.
Both exes unchanged (build.py `matches`, normal sha256 the same).

**Learned:** clang's `<intrin.h>` can't be used under modern.py: it includes `<xmmintrin.h>`, which resolves to VC7's
XMMINTRIN.H (the `-isystem` folders come before clang's own), and that breaks clang's pmmintrin.h. `<cpuid.h>` and the
builtins don't include anything. A real MSVC build reads its own headers, so it takes `<intrin.h>`.

**Next:** rtpng.c's `setjmp` (a modern CRT). For the Linux port, ssematml.c now has nothing to compile under
`GTA_PORT` and could leave `platform-units.cmake`; cpuext.c still has Win32's `_rwCPUGetOSName` (`GetVersionEx`).
