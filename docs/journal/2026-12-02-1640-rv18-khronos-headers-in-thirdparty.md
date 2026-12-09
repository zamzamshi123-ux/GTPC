# 2026-12-02: the Khronos GL ES, EGL and Vulkan headers committed in thirdparty/ (rv18, #4713)

Follows #4796 (rv17), whose journal left this to the maintainer: the user approved it on 2026-12-02. A Windows
developer building the clang exe (`tools/modern.py --link`) with only LLVM's installer had to fetch the Khronos GL ES
and EGL headers by hand into `GTASA_RENDER_INCLUDE` for OpenGL, and install the Vulkan SDK for Vulkan's headers. Only
build tools and documentation change: nothing the matching builds or the Linux port compile.

**Done:**
- **`thirdparty/khronos`**: `GLES2/gl2.h`, `gl2platform.h`, `gl2ext.h` from OpenGL-Registry at commit `6af574a1`,
  `EGL/egl.h`, `eglplatform.h` and `KHR/khrplatform.h` from EGL-Registry at commit `aa39a347`, byte for byte, plus the
  Apache-2.0 and MIT texts (the registries ship none; Vulkan-Headers' copies). These are exactly what
  `port/linux/renderer` includes (`RQES2.h`, `glue/rwmbr_gl.cpp`) and what those include; nothing includes a GLES3
  header. 331 KB.
- **`thirdparty/vulkan-headers-1.4.357`**: `vulkan/vulkan.h`, `vk_platform.h`, `vulkan_core.h`, `vulkan_win32.h` and the 12
  `vk_video/` headers `vulkan_core.h` includes, from Vulkan-Headers `v1.4.357` (`e3b1eec0`), the same version and
  bytes as nixpkgs' that the Linux port builds with, and its `LICENSE.md` and `LICENSES/`. 1.5 MB, nearly all
  `vulkan_core.h`. Needed: on Windows only the Vulkan SDK has
  them, and without the SDK there's no glslc either, but a SPIR-V table made elsewhere (`GTASA_VULKAN_SPIRV_TABLE`)
  gives the Vulkan renderer once the headers are there.
- **`modernrender.py`** looks in `GTASA_RENDER_INCLUDE` first (the override), then the two folders, then the devenv's
  profile, `VULKAN_SDK`'s `Include` and pkg-config as before. `vkspirv.py --gl-include` defaults to
  `thirdparty/khronos`, so making a table on another machine needs no headers either.
- Each folder has a `VENDOR.md` (upstream, commits, raw URLs, what was taken and left out, licence per file, sha256);
  `docs/third-party.md` has a section for them; `ide/README.md` and `README.md` drop the hand-fetched headers step.
  `tools/vendor-thirdparty.py` stays for release tarballs: these are single files at a commit, checked by sha256.
