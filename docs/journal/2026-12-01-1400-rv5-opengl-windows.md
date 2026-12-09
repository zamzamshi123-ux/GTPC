# 2026-12-01: OpenGL in the clang-built Windows exe, beside D3D9 (rv5, #4688)

Part of #4682 (renderer options, non-matching builds only), on rv2's `modern.py --link` (#4715) and rv3's selection
dialog (#4722) and render queue backends (#4720).

**Done:**

- **`tools/modernrender.py`**: `modern.py --link` now links RWMBR (`port/linux/renderer`: its driver, pipelines,
  glue, `render_null.cpp`'s D3D9 entry points and `renderer/pipes`) beside PC's D3D9 driver. RWMBR's units are compiled
  by clang as the Linux port's CMakeLists.txt compiles them, with a forced `port/windows/renderer/win32_compat.h`
  (C99's `snprintf`, `<stdint.h>`) for VC7's C runtime. Its render queue backend, GL ES 2's, is a set of its own with
  the prefix `gles2_` (rv3's rule, by per-object renames since lld-link has no `-r`).
- **Two driver sets in one exe.** The D3D9 units (the D3D9 part of `platform-units.cmake`) and RWMBR's units define
  the same names. Every strong name both define is renamed in each set's objects by `llvm-objcopy --redefine-syms`
  (`d3d9_`, `mbr_`; a C name's prefix goes after its underscore), so each set calls its own; the 146 functions the
  rest of the exe calls by those names go through `render_sets.s`'s jumps through a table that `PortRenderSetSelect`
  fills with one set's row (D3D9's until then). Data both define and the rest uses can't be dispatched: three are
  (`_rpSkinGlobals`, the DN pipeline's balance and the car pipeline's lighting multiplier, which the game sets), and
  RWMBR's units leave them to the D3D9 set's copy under `GTASA_RENDER_SET` (the same type in both). The script
  stops on any other. COMDAT copies of inline functions are left shared.
- **The Win32 layer** (`port/windows/renderer`): `window_win32.cpp` gives the `PortWindow*` functions RWMBR's glue
  calls on the window osw.cpp made (RwEngineOpen's displayID, taken in `render_null.cpp`'s `PortDeviceSystem`):
  a WGL context (opengl32.dll and the pixel format functions looked up, not imported), its swap and swap interval, the
  desktop's modes as full-screen ones, shown as a borderless window over the monitor with the back buffer scaled
  (no display mode change). `d3d9device_win32.cpp` is `RwD3D9GetCurrentD3DDevice`'s device while RWMBR renders: the
  caps, gamma ramp and front-buffer calls osw.cpp and Main.cpp make, on d3d9.h's C interface. `rwmbr_os.cpp`'s OS
  layer has a Win32 form (critical sections, semaphores, an event for the queue's sleep, CreateThread).
- **Desktop GL with the GL ES shaders**: the context is the compatibility profile wglCreateContext gives (4.1 or
  later needed: GLSL ES 1.00 is in its core). `gl_win32.cpp` is written from `GLES2/gl2.h` at each build: each GL ES
  function looked up in the context on its first call; its `glShaderSource` puts `#version 100` ahead of a shader
  without one (the pixel shaders), which a desktop context would read as GLSL 1.10.
- **osw.cpp** (NONMATCHING; `GTASA_RENDER_SETS` for modern.py --link's dispatcher, else D3D9 only, so the IDE's
  NonMatching build and cl 13 still compile it): OpenGL is offered when linked; WinMain selects the saved renderer
  before RenderWare starts (a driver registers its plugins in RwEngineInit); a different choice in the dialog saves it
  and starts the game again (CreateProcess, the new process waits for the old one and takes the chosen mode without
  the dialog); a renderer that fails to open falls back to D3D9 for the next start, with a message.
- ABI fixes RWMBR's units needed for MSVC's: GL's and EGL's stdcall on two hand-written declarations and
  `glBlitFramebuffer`'s pointer (its cdecl call corrupted the stack after the first scaled swap), DXT1/3/5 ATC
  converters declared with their real `void` result, `detailTilingFactor` declared `extern "C"` as defined.
- `GTASA_PORT_LOG=<file>`: the renderers' traces (a window program's stderr goes nowhere under Windows or wine).

**Verified** (the clang exe under wine 11 wow64, a fresh prefix in the scratchpad, its own Xvfb at :201, ALSA null,
Mesa llvmpipe through wine's opengl32): D3D9 by default; in the dialog Tab Tab Down chose OpenGL, the game restarted
on it (`renderer: WGL context, OpenGL 4.6 (Compatibility Profile) Mesa 26.3.0`) into the menus, the intro cutscene
and the world, CJ on the bike; the next start's dialog offered OpenGL again and ran it. Tab Tab Up chose Direct3D 9
again, restarted into D3D9 to the menus and the world. The matching builds and cl 13's non-matching link are
unchanged (gates in the PR).

**Not done** (sub-issues of #4682):

- **Vulkan on Windows** (#4724) needs shaderc (glslang) for Windows: nixpkgs has none (glslang isn't available for
  i686-windows), so it needs a new source; asked in its issue.
- #4725: a real full-screen mode change and the GL frame's screenshot (psGrabScreen gets a black surface).

**Learned:**

- MSVC's C++ names carry the return type and data names are mangled, so declarations that disagree with their
  definitions (harmless in Itanium's names) don't link; and a cdecl pointer to a stdcall GL function survives until
  the stack is used again.
- LINK 7.0 ignores `/alternatename` (LNK4229), so a weak default for a function only one link defines has to be a
  define instead.
