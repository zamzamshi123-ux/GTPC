# 2026-12-04: peds and CJ invisible on 64-bit Windows: D3DX9_43's shader flags (x64c, #4982)

**The report** (relayed by the user): in "the 64-bit version", characters are missing or invisible. Not said which
build, so all three were checked with the scene hook (`port/linux/tools/scene-hook.patch`, in a scratch tree only) on
shadow-noon (camera close over CJ in Grove Street), with peds allowed (a scratch `GTASA_SCENE_PEDS` density):

| Build | Before | After |
|---|---|---|
| Linux x86-64 port (llvmpipe, Xvfb) | CJ, his shadow and peds drawn, as i386's frame | unchanged (the fix is `_WIN64` only) |
| IDE Normal x64, MSVC 14.52 (vs2025), GTX 1050 | no CJ, no shadow, no peds (3 of 3 runs) | all drawn (2 of 2) |
| clang x64 exe (`modern.py --link --x64`), GTX 1050 | no CJ, no shadow, no peds in 3 of 4 runs | all drawn (2 of 2) |

**Ruled out first:** CPU state. A per-frame log of the player ped (scratch, in the hook) had it visible, alpha 255, its
atomic's render flag set, a sane world bounding sphere, a skin, and sane hierarchy matrices and blend frames, in the
MSVC build. MSVC's optimiser either: RenderWare's and then the whole game's projects at `/Od` (`_CL_`, the debug-only
calls left to `/FORCE:UNRESOLVED`) drew no characters either.

**Cause:** a scratch log in `_rpD3D9GenerateVertexShader` showed every `D3DXAssembleShader` call returning
`D3DERR_INVALIDCALL` (0x8876086c) with no error text, in both x64 builds. The call passes
`D3DXSHADER_SKIPVALIDATION` from DirectX 9.0b's `d3dx9shader.h`, `1 << 2`. 9.0b's D3DX is a static library with no
x64 build, so x64 links `d3dx9_43.dll` (Microsoft.DXSDK.D3DX, #4844), where the flags moved: `SKIPVALIDATION` is
`1 << 1` and `1 << 2` is `D3DXSHADER_SKIPOPTIMIZATION`, which the assembler refuses. A test program against the same
DLL: flags 0 and 2 assemble the skin shader, 4 fails with 0x8876086c (FTZ/DAZ make no difference). With no vertex
shader the D3D9 skin pipeline draws nothing, so the skinned atomics (every ped, CJ, and their real-time shadows, which
render the clump through the same pipeline) were missing; everything else uses the fixed-function pipes. Win32 builds
link 9.0b's static `d3dx9.lib`, whose values match its header; the Linux port has no D3DX.

One clang run of four drew them before the fix; not explained (a device or setting that took CPU skinning,
`_rwD3D9SkinUseVertexShader`, is the likely way; not shown).

**Fix:** `d3d9vertexshader.c` redefines `D3DXSHADER_SKIPVALIDATION` to the DLL's `1 << 1` under
`GTA_PORT && _WIN64`, after 9.0b's header. The call's text is unchanged; VC6 never sees it. `ide/README.md`'s D3DX9
note says so. Port-fixes wiki entry added.

**Gates** (Linux, the final tree): build.py `matches`; gta_sa.exe and gta_sa_original.exe 23343eaae1b8ec10; try-func
--all 0 failed; --nonmatching --link-only built; check-relocation 0 bytes unexplained, 0 alignment lost; count-windows
at least the csv's; gen-ide --check 0; check-build-tools 0 problems; securom --check-tool byte for byte.
