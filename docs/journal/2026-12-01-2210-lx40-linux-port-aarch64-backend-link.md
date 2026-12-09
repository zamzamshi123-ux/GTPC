# 2026-12-01: Linux port: the aarch64 cross build links again, backends renamed without a `-r` link (lx40, #4764)

CI's `build (aarch64)` failed to link on main from #4749 on (runs 46724287763 to 46742594285): ld.lld reported
undefined symbols with empty names, referenced from `rq/rq_vulkan.o` (from `vk__ZN14RQVertexBuffer6CreateEPKvj`,
`vk__ZN2vk9CacheInitEv`, the `VKVertexBuffer`/`VKIndexBuffer`/`VKVertexState` vtables ...; `gh run view --log-failed`
prints the names blank, the raw job log has them).

**Cause:** `port/linux/tools/prefix-backend.py` linked each render queue backend's set into one relocatable object
(the compiler's `-r`) before renaming its symbols. In the cross build that link is the nix shell's lld, LLVM 21.1.8,
and its output has some local `STT_SECTION` symbols with `st_shndx` 0 (undefined): relocations against Buffer's
`.data.rel.ro`, `.text`, string sections ... point at a symbol with no name and no section. Reproduced locally with the
workflow's configure line:

- `RQVKBuffer.cpp.o` alone, or with any other Vulkan unit, links clean; with `RQVKDevice.cpp.o` (any order) it gets
  7 to 13 such symbols, a different count on each run (ASLR-dependent; `--threads=1` doesn't help, `setarch -R` makes
  it repeatable). Renaming `.text.unlikely.`/`.text.startup`, removing `.eh_frame`, `.llvm_addrsig` or the debug
  sections don't stop it. lld 22 (in the store as rocm's) writes none.
- Not new with #4749: the pre-#4749 `RQVKDevice.cpp` gives 3 such symbols in the full set, but there only debug
  sections referred to them, which lld doesn't report; #4749's larger `RQVKDevice.cpp` moved them into `.text` and
  `.data.rel.ro` references. The x86 builds use the host's GNU ld for `-r` and never had it.

**Fix:** no `-r` link. `prefix-backend.py` takes the union of the set's definitions (and of its undefined references,
minus those, for the dispatcher check), writes one rename list, and runs `objcopy --redefine-syms` on each object into
`rq/<backend>/<object's file name>`; CMake lists those objects (one per source of the set, named as CMake names its
objects) and links them into `gta_sa` directly. `objcopy --redefine-syms` renames references as well as definitions,
so a set's cross-unit calls go to its own prefixed symbols, as after the merged rename; the weak inline copies and
their COMDAT groups are renamed in each object the same way. The `RQ_LINK` setup (#4719's target and `-fuse-ld` for the
cross `-r`) is gone. `docs/linux-port.md` updated.

**Verified:** the aarch64 cross build (workflow's configure line, `nix-shell --arg arm64 true`) links, `gta_sa` is
AArch64; the i386 nix build with Vulkan and `GTASA_PORT_RQ_TEST_BACKEND=ON` (three backends) and the x86-64 nix build
link, and the GL and Vulkan render checks start on llvmpipe/lavapipe (see the PR).
