# 2026-12-01: the clang-built Windows exe links and plays (rv2, #4684, #3741)

**Done:**

- **`tools/modern.py --link`** compiles every file of `src/` with clang for i686-pc-windows-msvc and links the
  objects with LLVM's `lld-link` into `build/modern/gta_sa.exe` (`--fixes`: `build/modern-fixes/`, with `GTA_FIXES`).
  The link is in the new `tools/modernlink.py`. It takes link7.py --nonmatching's object list and order, with clang's
  objects in place of cl's. ML still assembles `src/`'s three `.asm` files and asm/'s HASP4 leftovers, and the
  resources are build.py's `gta_sa.res`. libjpeg, libpng and zlib are compiled by clang from `thirdparty/`, with
  libsource.py's patches applied. The deps' libraries are searched as LINK searches them.
- **CRT: VC7's LIBCMT/LIBCPMT** (plus OLDNAMES), as in the cl 13 link. modern.py's C++ flags already keep clang's
  objects to what VC7's runtime has. A modern CRT would mean compiling every file against MSVC's STL/UCRT headers
  (#4559) and a download, and the 32-bit build doesn't need either. The objects' own `/DEFAULTLIB` (clang writes
  `libcmt.lib` in lower case) are dropped, and the libraries are given by path.
- **Linker: lld-link 21.1.8**, the same LLVM as the devenv's clang. It's in the nix store, and `devenv.nix` now lists
  `llvmPackages.lld`. Nothing was downloaded.
- **Aliases:** the 9 names only `config/aliases/` joins become `/ALTERNATENAME`, found by link7.py's `aliases_for`
  from lld-link's undefined names (`/DEMANGLE:NO`, so the decorated names can be read).
- **What it took to run:** `-fno-strict-return`, because vorbisCloseCB has no `return` and clang put a `ud2` there,
  which was the first crash, on the first Ogg stream's close. `-fno-strict-aliasing` was added too, matching the
  Linux port. `wincrt0.obj` is given first, because lld-link otherwise pulls LIBCMT's `crt0.obj` for `__amsg_exit`
  before it looks for the entry point. modern.py's case-insensitive header overlay now handles subfolders too
  (`<sys/types.h>` for libpng): it used to give nested folders by full path, which matched nothing.
- `modernlink.EXTRA_UNITS` / `EXTRA_INCLUDES` are where the OpenGL and Vulkan renderer units go (#4685-#4688).
  modern.py compiles and links them after `src/`.

**Verified:** see the PR (playtests under wine with a fresh prefix in the scratchpad, its own Xvfb, ALSA null).

**Learned:**

- lld-link resolves archive members before the entry point, so an object that both crt0 and wincrt0 define pulls in
  whichever member the index names first. Give the start-up object explicitly.
- A clang Windows build of cl-era code needs the same "cl semantics" switches as the Linux port
  (`-fno-strict-return`, `-fno-strict-aliasing`). The clang `ud2`s that are left are in the deleting destructors of
  abstract classes, which are never called.
