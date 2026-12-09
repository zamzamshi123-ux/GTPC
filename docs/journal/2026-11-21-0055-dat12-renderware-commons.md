# 2026-11-21: dat12, the rest of RenderWare's commons placed (#2746)

**Done:** the linker's commons area (c9b0a8-c9c080) has no RenderWare bytes left in asm/. The SDK libs' objects
(reference only) say which file has each common and its size; these had none in our sources, only `extern`s:
- d3d9device.c: `_RwD3D9D3D9ViewTransform`, `dgGGlobals`, `_RwD3D9AdapterInformation`, `_RwD3D9ZBufferDepth`,
  `_RwD3D9DeviceCaps` and `Present` (c9bc80-c9c078), defined with no value in the SDK object's declaration order (its
  symbol table has them in reverse) ahead of the file's `.data`;
- d3d9vertexshader.c: `_rxD3D9VertexShaderConstants[128]` (c9b0c0-c9b8c0);
- p2altmdl.c: `_rxExecCtxGlobal` (c9bc40).

`data-rows.py bss` placed the eight. The alignment gaps between the commons are now the rows' room before them
(symptom 2026-11-21-0055-a-commons-alignment-gap-*), the first one LIBCMT's a_loc.obj slot's. Five asm files are gone
(00c9b0a8, 00c9bc24, 00c9bc64 and the two the cuts made).

**Left:** c9c080 to the end of `.bss` (asm/bss/00c9c080_unk_c9c080.asm) is LIBCMT's commons (heapinit.obj's
`__crtheap`, ioinit.obj's `___pioinfo`, mbctype.obj's `__mbctype`/`__mbcasemap`, _file.obj's `__bufin`, sbheap.obj's
eight, crt0dat.obj's `___mbctype_initialized` at c9d430 and the rest) and the section's slack after them. They're the
C runtime's (#2745), and libraries.py leaves a library's commons to the asm, so they stay.

**Gates:** build.py `matches`, the original exe's sha256 23343eaae1b8ec10..., the patched one config's, try-func.py
--all 0 failed, --nonmatching built, check-relocation.py 0 bytes unexplained. data-coverage.py on 2abe17a76 and
after: `.bss` 0x6b1c bytes in 30 files to 0x5ebc in 27; `.data` and `.rdata` unchanged.
