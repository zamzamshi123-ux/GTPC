# cpuext's _rwCPUGetOSName

## Done

- `_rwCPUGetOSName` (80dd90, #380) is a draft in `src/RenderWare/driver/common/cpuext.c`. Android's cpuext has no such
  function and the SDK object names it. It's reversed from the asm: `GetVersionEx` with an `OSVERSIONINFOEX`, retried with
  an `OSVERSIONINFO`, then the name, version and service pack written with `rwsprintf`. All twelve strings get their
  alias rows. Everything but the frame is the original's: cl aligns it to 8 bytes.
  `<string.h>` and `<windows.h>` are included under `NONMATCHING`, as only the draft needs them.

## Learned

- A `memset` of a large local struct, followed by a call, makes cl 13 align the frame in most shapes tried
  (docs/symptoms/2026-11-11-1137-a-memset-local-can-align-the-frame.md).

## Left

- `_rwCPUGetCPUName` (80d680, 0x560 bytes of inline `cpuid`) is free in #380, not started.
