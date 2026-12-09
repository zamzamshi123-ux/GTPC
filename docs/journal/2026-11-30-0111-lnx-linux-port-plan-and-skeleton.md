# 2026-11-30: Linux port, plan and skeleton (lnx, #4427)

**Done:**

- Scoped the Linux x32 port the user asked for. It is separate from the IDE solutions, uses Android's render and audio
  code, and keeps PC's behaviour.
- Wrote the plan, inventory, Android counterparts, the list of Android differences not to take, dependencies and risks
  in [docs/linux-port.md](../linux-port.md).
- Added the skeleton in `port/linux/`:
  - CMake for gcc/clang `-m32`;
  - a forced compat header and Win32/DirectX type stand-ins;
  - the Win32 subset on POSIX (`platform/win32.cpp`) and MSVC CRT functions glibc lacks (`platform/crt.c`);
  - `platform-units.cmake`, with the 54 units to be replaced;
  - `tools/compile-report.py` and `tools/inventory.py`.
- `src/` is unchanged.
- Measured: 415 of the 416 port units compile with clang 21, 411 with gcc 16. None of the 54 platform units do, as
  expected.

**Learned:**

- Most of the game is portable as it is. Once `__int64`, `__declspec(align)`, the CRT's `stricmp` names and the
  shared headers' Win32/DirectX member types (`DIJOYSTATE2`, `DSCAPS`, `WAVEFORMATEX`, `CRITICAL_SECTION`, `IStream`)
  have stand-ins, only the units that call the platform APIs fail.
- General.h defines `strcasecmp` as `stricmp`, so the compat header can't map one onto the other. It goes through an
  inline function of its own.
- cl 13's template parsing hides two-phase-lookup errors in TaskSeekEntity.h (`CPedGroups`,
  `CTaskSimpleStandStill`): clang needs `-fdelayed-template-parsing`, and gcc still refuses four units.
- cl 13's C++98 lets a definition leave out its declaration's `throw()` (AnimBlendClumpData), so the port builds as
  `gnu++98`.
- Four units include the DirectX SDK's headers by relative path into `deps/` only for where the matching build places
  GUIDs (Building, carctrl, conversations, gamelogic). They need a `PLATFORM_LINUX` guard in `src/`.
- Android's `driver/mbr` reads PC D3D9 native textures (`_rwOpenGLNativeTextureReadD3D9`).
- This machine has no 32-bit glibc headers. The measurement used an empty `gnu/stubs-32.h` in the scratchpad.
  Nothing was downloaded.

**Next:** the user's OK on the dependency list, then phase 1, the platform layer on SDL2 (docs/linux-port.md).
