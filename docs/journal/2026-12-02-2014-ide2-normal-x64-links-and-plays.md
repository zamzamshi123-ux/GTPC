# 2026-12-02: the IDE projects' Normal x64 links and plays (ide2, #4835)

Built on #4840 (ide1's two configurations, open). Normal's link also needs #4834 (open): every build below had it
merged into the copied `src/`.

**What changed:**
- **D3DX9 for x64**: Microsoft's `Microsoft.DXSDK.D3DX` 9.29.952.8 from nuget.org (approved by the user). The
  package's sha512 is nuget.org's catalog value; its author signature is Microsoft Corporation's (DigiCert), valid at
  signing (`openssl cms -verify -attime`), with nuget.org's repository countersignature, and the signed content hash
  equals the package's own (the zip without `.signature.p7s`). `tools/fetch-deps.py` fetches it to `deps/dxsdk-d3dx/`
  (sha256 `ead0906a...`), `extract-deps.sh` takes x64's `d3dx9.lib` and `D3DX9_43.dll` with the licence and notice into
  `deps/dxsdk-d3dx/build/`, and `package-deps.py` packs that folder (**the deps zip needs a new upload for it**; not
  uploaded). Its licence lets the DLL go out with an application, not the package as such (section 4e), which is the
  same question the zip's other SDKs raise. x64 links that `d3dx9.lib`; vs2025 copies the DLL next to the exe with
  Visual Studio's own Copy file item (`CopyFileToFolders`), not a build step. The game's files include DirectX 9.0b's
  D3DX headers by path, and `D3DXAssembleShader` and the six maths functions are declared the same in both, so no
  header changes.
- **Ogg Vorbis**: libogg 1.3.6 and libvorbis 1.3.7 from downloads.xiph.org (approved; sha256 equal to Xiph's
  `SHA256SUMS` and, for libogg, GitHub's release digest), vendored byte for byte in `thirdparty/` with `VENDOR.md` and
  checked by `tools/vendor-thirdparty.py`: libogg's two sources, libvorbis's decoder and `vorbisfile` (no encoder).
  They are the `libogg` and `libvorbis` static-library projects of the three solutions, for Win32 and x64; Win32 Normal
  no longer links the 1.0.1 SDK's `vorbisfile.lib`.
- **EAX** (`GTASA_PORT_NO_EAX`, x64's defines): `AEAudioHardwarePC.cpp` creates the device with `DirectSoundCreate8`;
  `InitialiseEAX`'s property sets then fail and leave `m_nDA8` 2, as on a card without EAX.
- **QuickTime** (`GTASA_PORT_NO_QUICKTIME`): `AudioFileQT.cpp`'s `loadQuickTime` is false, as on a PC without
  QuickTime; `CAudioFileQT` keeps its members for `CreateDecoder`, returning what PC's do when `Initialise` failed.
- **`GetDirectXVersion`** (`osw.cpp`, `GTA_PORT && _WIN64`): it loads `D3D8.DLL` to tell DirectX 8, and 64-bit
  Windows has no 64-bit `D3D8.DLL` (only `SysWOW64`'s: checked on the laptop), so x64 returned 0x700 and `psInitialize`
  stopped with "DirectX 9 required". The test is left out on x64; `D3D9.DLL`'s decides.
- **The 13 C4311 truncations**, each under `#if !defined(GTA_PORT)` / `#else` with `uintptr_t`, the form #4443 used:
  `AEStreamingChannel.cpp` (3: the buffer plus the bytes read; Windows' 64-bit `unsigned long` is 32 bits, which the
  Linux port's LP64 never saw), `CustomBuildingDNPipeline.cpp` (the atomic's spread over 16 frames, the Linux port's
  form `(uint32)(uintptr_t)`), `d3d9rendst.c` (a render state's value from its `void *`), `skind3d9.c` (the vertex
  shader constants' count), `stdkey.c` (a key frame's byte offset) and `native.c` (4: a material's index kept in its
  pointer). MSVC x64 reports no C4311 now; the 64 C4312 left are values widened into a `void *` (render states,
  callbacks' data) and RenderWare's `0xffffffff` sentinels.
- **`CustomCarEnvMapPipeline.cpp`** (`GTA_PORT && _WIN64`): the first car crashed in `RwD3D9SetTexture` (AV reading
  8, in d3d9.dll; found with a vectored handler's unwind in a scratch build, symbolised with `llvm-symbolizer` and the
  PDB). The env map plugin's DFF data is PC's 24 bytes with a 32-bit pointer: with 64-bit pointers the read left the
  pointer as stack garbage. The Linux port's x86-64 build fixed its own copy (#4668); src/'s D3D9 copy now does the
  same: the read leaves it NULL, the write and the size callback keep PC's 24 bytes.
- `tools/gen-ide.py` (libogg/libvorbis projects, per-platform libraries, x64's defines, the DLL's copy), `ide/`,
  `ide/README.md`, `docs/third-party.md`, README.md's deps table.

**On the laptop** (Visual Studio 2026 18.12.1, MSVC 14.52; vs2025, `msbuild /p:Configuration=Normal`): Win32 and x64
both 0 errors (306 C4838, 219 C5287, 16 C4805 and a few others each; x64 also the 64 C4312). Runs with
`port/linux/tools/scene-hook.patch` applied in a copy, the run's own user folder (`GTASA_SCENE_USERDIR`), 90 s caps,
x64 as `gta_sa.exe` in `game-clang` for the GTX 1050 (the folder's own exe put back after):

| Run | Result |
|---|---|
| x64 main menu, GTX 1050 | menu in 14 s (`nvidia-smi` lists the process); with the intro, 130 s (Win32: 128 s; DirectShow's movies are 64-bit on Windows) |
| x64 main menu, HD 630 | menu in 14 s |
| x64 Grove Street at noon, GTX 1050 | 108.5 fps; saved to the first slot (`saved 0`) |
| x64 Grove Street at noon, HD 630 | 103.2 fps (Win32 on the HD 630: 106.7); against Win32's frame PSNR 38.3 dB, 183 pixels over 10% |
| Win32 loads x64's save, HD 630 | `loaded player 2475.00 -1668.00 13.32 area 0 clock 18:04 day 2 money 4464` |
| x64 loads Win32's save, GTX 1050 | the same line, 4 runs of 5; the first stalled on the loading screen (not reproduced in 4 more with a stack watchdog; the game's own loading race, #4677-like, is the likely cause, not shown) |
| x64 loads its own save | the same line |
| sound at the menu | the default endpoint's peak meter (`IAudioMeterInformation`): 0 with no game, 0.006-0.01 with x64's and with Win32's menu |

`psInitialize`'s and the env map's faults were found with scratch-only instrumentation (a file log, a vectored
exception handler unwinding with `RtlVirtualUnwind`, a watchdog dumping the main thread's stack), none of it committed.

**EAX and QuickTime from the Linux port's code** (the user's question; nothing downloaded): see the comment on #4835.
In short: on Windows the movies are DirectShow's, so the port's FFmpeg movie player isn't needed; QuickTime's user
tracks can be decoded by Windows' own Media Foundation (no library, both platforms) in `usertracks_ffmpeg.cpp`'s
shape; EAX's reverb needs `dsound_openal.cpp` on OpenAL Soft (LGPL-2.1+, a prebuilt DLL, or built from source only by
VS2019 and later as it needs C++20), on both platforms, since EAX.DLL gives no reverb on Windows Vista and later
anyway.

**Gates** (Linux, the final tree): see the pull request.
