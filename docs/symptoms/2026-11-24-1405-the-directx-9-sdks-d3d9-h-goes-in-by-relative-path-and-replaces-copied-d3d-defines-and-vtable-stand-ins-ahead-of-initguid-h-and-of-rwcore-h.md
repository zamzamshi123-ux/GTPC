# The DirectX 9 SDK's d3d9.h goes in by relative path and replaces copied D3D defines and vtable stand-ins, ahead of initguid.h and of rwcore.h

Family: tools

**Symptom:** a file copies Direct3D 9's defines (`D3DLOCK_*`, `D3D_OK`, `D3DFMT_*`, `D3DCAPS2_*`), its structs
(`D3DCAPS9` with pads, `D3DGAMMARAMP`, `D3DDISPLAYMODE`) or its interfaces as a struct of slots called through
`lpVtbl` or `IDirect3D*_Lock`-style macros. build.py's include path is only `src` and the RW SDK's d3d9 folder
(tools/build.py:150), so no file can name `<d3d9.h>`. Under the 2026-11-24 ruling these copies are declarations
outside their home.

**Try:** include `deps/dx90bsdk/sdk/Include/d3d9.h` (the DirectX 9.0b SDK's) by its relative path, as d3d9dxttex.c:2
already did. It gives the same bytes under both compilers:

- VC6 RenderWare: native.c:2 (mac, #4071) and rpanisot.c:12, which had a `D3DCAPS9` stand-in (sti, #4078).
- cl 13: osw.cpp:12 and CustomCarEnvMapPipeline.cpp:9 (aud45, #4074).

What changes with it:

- **Interfaces.** A C++ file calls the SDK's methods: `vertexBuffer->Lock(...)` and `vertexBuffer->Unlock()`
  (CustomCarEnvMapPipeline.cpp:238, 311), not slots through `lpVtbl`.
- **Pads.** A pad becomes the SDK's field. osw.cpp's `m_fieldec` is `D3DCAPS9::DeclTypes`, and its `0x80` is
  `D3DDTCAPS_DEC3N` (osw.cpp:2092-2094). GetRefreshRate's `format` is a `D3DFORMAT`.
- **Signedness.** An SDK field is a `DWORD`. Where the exe tests it signed, the read needs a cast and a note:
  `(Int32)pCaps->MaxTextureBlendStages > 1` (CustomCarEnvMapPipeline.cpp:947-948, from `cmp [eax+94h], 1; jle`).
- **initguid.h.** In a file that defines GUIDs, d3d9.h goes ahead of `<initguid.h>`, so its IIDs are only declared
  (osw.cpp:11-12 and 49). The file's GUID `.rdata` run comes out as before.
- **rwcore.h.** The SDK's d3d9 rwcore.h declares `_RwD3DDevice` only `#ifdef _D3D9_H_` (rwcore.h:3376-3378), so
  d3d9.h has to come before rwcore.h. A unit that gets rwcore.h from the precompiled header has already parsed it
  without d3d9.h, so TexturePool.cpp keeps its own `extern "C"` copy, tagged `FAKEMATCH (#4061)`
  (TexturePool.cpp:8-11 (at 9dc06b1e8)).

Before trusting a copy's comment that the SDK lacks a declaration, grep the SDK's headers.
CustomCarEnvMapPipeline.cpp's `extern "C"` `RwD3D9SetLight` and `RwD3D9EnableLight` said "not in the SDK's headers",
but rwcore.h:3706 and 3709 declare both, and aud47 (#4081) dropped them. hom (#4083) dropped osw.cpp's copies of
`RwD3D9DeviceSupportsDXTTexture`, `RwD3D9GetCurrentD3DDevice` and `RwD3D9ChangeVideoMode`, and xpr (#4086)
CustomPipelinesCommon.cpp's `RwD3D9SetMaterial` and four `_rwD3D9*` copies, for the same reason.
