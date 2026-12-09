# 2026-11-23: def, the pipelines' plugin macros and the SDK's own d3d9.h (#3906)

The fourth part of #3906. The inventory is in 2026-11-23-0631-def-one-home-for-the-repeated-defines.md.

**Done:**
- `ENVMAPPIPEDATAPTRPTR` and `ENVMAPPIPEDATAPTR` -> CustomCarEnvMapPipeline.h, after the class whose
  ms_envMapPluginOffset they read. The three copies were identical: CustomCarEnvMapPipeline.cpp,
  CustomBuildingPipeline.cpp and CustomBuildingDNPipeline.cpp, each of which also has its own in Android's. The header
  is in the precompiled header, and a macro takes no symbol number. The specular map plugin's pair stays in
  CustomCarEnvMapPipeline.cpp, its only user.
- The D3D9 stand-ins that CustomBuildingPipeline.cpp and CustomPipelinesCommon.cpp shared with
  CustomCarEnvMapPipeline.cpp (D3DTSS_\*, D3DTA_\*, D3DTOP_\*, D3DDECL\*, D3DRS_\*, D3DLOCK_NOSYSLOCK, D3DTTFF_DISABLE,
  D3DMCS_MATERIAL, D3DCOLOR_ARGB and the structs) are gone from both. Each now reads the DirectX 9.0b SDK's own d3d9.h,
  as CustomBuildingDNPipeline.cpp already did, without <initguid.h>, since the original's files have none of its IIDs.
  CustomBuildingPipeline.cpp's vertex buffer and declaration calls are C++ calls, as DN's are. Same bytes.
- CustomCarEnvMapPipeline.cpp keeps its stand-ins, which are now its own and no longer repeats. It can't read the SDK's
  header: its D3DCAPS9 stand-in has MaxTextureBlendStages signed, because IsEnvirinmentMappingSupprted compares it
  signed (`cmp [eax+94h], 1; jle`), and the SDK's DWORD would compare unsigned.
- `D3DSGR_CALIBRATE` was in Main.cpp and osw.cpp. Main.cpp now reads the SDK's d3d9.h as well, instead of its stand-in
  IDirect3DDevice9 (24 virtuals, for SetGammaRamp), its D3DGAMMARAMP declaration and its copy of the constant, so
  osw.cpp's copy is the only one left. osw.cpp keeps its stand-ins for now: it has a whole IDirect3D9/device subset of
  its own, which would be a PR of its own to replace.

**Learned:** the SDK's d3d9.h comes into a cl 13 game file with no other change. It brings windows.h, but neither the
pipelines nor Main.cpp have a name it redefines, and since none of these units has a count-fragile function, the extra
declarations don't matter. A C-style `p->lpVtbl->Lock(p, ...)` and the C++ `p->Lock(...)` compile to the same bytes,
which DN had already shown.

**Next:** osw.cpp's D3D stand-ins could go the same way. src/RenderWare's repeats (RWERROR in 20 files, rwPLUGIN_ID in
18, FLOATASINT, WEIGHTBITS, RwFrameGetRootMacro) follow the RW SDK's own per-file convention: rwPLUGIN_ID differs per
file, and RWERROR reads it. They were left alone, as were FLOATASINT's two bracketings (brackets are bytes).
