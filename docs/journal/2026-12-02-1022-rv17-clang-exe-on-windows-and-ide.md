# 2026-12-02: the clang exe built on Windows with LLVM's installer, and the IDE's Modern configurations (rv17, #4713)

Part of #4682. Until now `tools/modern.py --link` was only run on Linux; the exe was copied to the Windows laptop. This
makes the build itself work for a Windows developer who has Python, `deps/`, LLVM's installer and (for Vulkan) the
Vulkan SDK, and no Visual Studio. Only build tools change: nothing the matching builds compile.

**Done:**
- **LLVM's tools found where its installer puts them** (`vc7.llvm_tool`): the PATH's, else beside clang, else the
  folder the installer's registry key `HKLM\SOFTWARE\LLVM\LLVM` names, else `%ProgramFiles%\LLVM\bin`. The installer
  doesn't add itself to the PATH by default. `modern.py` takes clang that way (`--clang`/`GTASA_CLANG` still win), and
  lld-link is looked up after clang, so it's found beside it. `modernrender.find_tool` looked for `llvm-objcopy`
  beside clang without `.exe`, which can't be found on Windows.
- **lld-link's response file:** `/OUT:`, `/MAP:` and `/PDB:` had unquoted paths, so a checkout under a folder with a
  space (`C:\Users\A Name\...`) broke the link on any host. Their values are now quoted, and the file is written as
  UTF-8, which is how lld-link reads it.
- **Host encodings:** `HEADER_FIXES` read and write deps/'s headers as latin-1 (byte for byte; Windows' default is a
  code page). The GL ES and Vulkan headers are read as UTF-8, and `renames.txt` is written with `\n` lines.
- **Vulkan's host program without Visual Studio** (`vkspirv.vc7_generator`): on Windows a host `clang++` wants MSVC's
  headers and libraries. `spirv-sources` is now built the way the exe's own code is: clang for
  `i686-pc-windows-msvc` against VC7's headers (with `modern.py`'s fixed copies, now `fixed_headers(folder)`) and
  `win32_compat.h`, then LIBCMT and lld-link. Its two `%016llx` became two `%08x` halves, since VC7's printf has no
  `ll`: the first run under wine faulted in `_vscprintf`, reading the key's high half as the `%s` pointer.
  `GTASA_HOST_CXX=vc7` takes that path on any host, where the program runs under wine. glslc and the Vulkan headers
  are also found through `VULKAN_SDK` (the SDK installer sets it).
- **A table made elsewhere** (`GTASA_VULKAN_SPIRV_TABLE`), for a host without glslc. It's taken once every key the
  host program writes for this tree is in it, and otherwise refused as another revision's. With no host program it's
  taken unchecked.
- **IDE:** `gen-ide.py` gives the NMake projects (vs2005, vs2010, vs2025) **Modern** (`modern.py --link --verbose`)
  and **ModernOpt** (`--link --opt --verbose`). Each one debugs its exe in `deps\game` with its PDB, and defines
  `NONMATCHING` and `GTASA_RENDER_SETS` for IntelliSense. `ide.py` checks for clang and lld-link (`GTASA0009`) and for
  a matching build's map and resources (`GTASA0005`), counts clang's `file(line,col): error:` lines as errors, and
  cleans `build/modern` or `build/modern-opt`. VS.NET 2002's solution doesn't get them, because it's the original's
  toolchain.
- ide/README.md has "On Windows, with LLVM's installer", and README's Getting started has a paragraph on the
  clang-built exe.

**Checked on Linux:**
- `modern.py --link` with `GTASA_HOST_CXX=vc7` linked with D3D9, OpenGL and Vulkan (694 objects).
- `ide.py rebuild ModernOpt`, `build Modern` and `clean` worked. A missing lld-link gave `GTASA0009`.
- The VC7-built host program, under wine, wrote the same 2,858 files as the native one (its manifest has CRLF lines,
  which Python reads the same). The table is byte for byte the native one's.
- A given table with one entry removed was refused. The unmodified one was copied.
- In a folder named `space dir (x86)`, lld-link read the response file with both `--rsp-quoting=windows` and the
  POSIX default.
- `vc7.llvm_tool` found `clang.exe`, `lld-link.exe` and `llvm-objcopy.exe` in a stand-in `%ProgramW6432%\LLVM\bin`.
- Under `ntpath`, `modern.py`'s object stems equal `modernlink.py`'s for the D3D9 units.
- `ide.cmd` under wine's `cmd.exe`, called as Visual Studio's NMake step calls it, passed `build Modern` to the
  Python it was given.
- `gen-ide.py --check` passes, and the project files parse as XML.

**Not tried (no Windows here):** LLVM's real installer and its registry key, Python for Windows running all of it,
the Vulkan SDK's glslc and headers, the VC7 host program run natively, Visual Studio loading the new configurations
and its debugger reading lld-link's PDB.

**Learned:**
- Wine runs an ELF program from `cmd.exe` but not a shell script, and `%ERRORLEVEL%` comes back 32767, so `ide.cmd` →
  a Linux Python can only be checked for the arguments it passes, not run to the end.
- The OpenGL renderer needs the Khronos GL ES and EGL headers, and nothing a Windows developer installs (LLVM, the
  Vulkan SDK) has them. They have to come from the Khronos registry into `GTASA_RENDER_INCLUDE`. Shipping them in the
  repository (they're MIT/Apache-licensed) would remove that step; that's for the maintainer to decide.
