# 2026-12-02: the IDE projects' two configurations, Matching and Normal (ide1, #4839)

The user's redesign of the IDE projects (2026-12-02): every solution has **Matching** (Win32: the original's tools
from `deps/`, through Python for now, LINK 7.0's link) and **Normal** (Win32 and x64: the IDE's own compiler, a plain
native project with nothing run at build time). Compact, NormalMatching, NormalX32, Modern and ModernOpt are gone
from `ide/`; `tools/modern.py` (clang) stays a command-line build.

**What changed:**
- `tools/gen-ide.py` writes, for vs2005, vs2010 and vs2025, five projects: `gtasa` (Matching's Makefile project, and
  Normal's application of `src\Game\` and the resources) and `renderware`, `zlib`, `libpng` and `libjpeg`, Normal's
  static libraries, which the solution's Matching doesn't build. vs2025's use the installed Visual Studio's toolset and
  newest Windows SDK; vs2010's ToolsVersion 4.0 (v100); vs2005's `.vcproj` 8.00 with `/X` and VS2005's own include
  folders named, so that the DirectX 9.0b and VS.NET 2002 Platform SDK headers come after them. vs2002 keeps only
  Matching (its native game/renderware compile and LINK 7.0's link through link7.py, what CompactLink7 and
  NormalMatchingLink7 were); it has no Normal, as VS.NET 2002's cl 13 can't compile `GTA_PORT`'s intrinsics and
  without them RenderWare's `.asm` files need ML as a custom build step.
- `tools/ide.py` has Matching alone: `build.py --link7` (`build.py` once `LINK7_BY_DEFAULT` is True), and VS.NET
  2002's `--compiled` link and passes. No GNU ld or MSYS2 check, no LLVM.
- `ide/jpeg-6b/`: libjpeg 6b with the game's changes (`libsource.prepared`), written by gen-ide.py and checked by
  `--check`. Normal can't take `thirdparty/jpeg-6b` as it is: the game passes four bytes a pixel (`RGB_PIXELSIZE` 4)
  and the folder has only the members the game links, so the release's `jmorecfg.h` options ask for twelve that
  aren't there (`jpeg_idct_islow`, `jinit_phuff_decoder`, the quantizers...: LNK2019, seen). A `jmorecfg.h` of its own
  can't be put ahead of it either: `jpeglib.h` includes the one in its own folder first, whatever the `/I` order. That
  is also worth knowing for #4817's option A (committed patched files beside an unpatched `jpeglib.h`).
- `src/Game/Renderer/StencilShadows.cpp`: `AreStencilShadowsEnabled` is an inline other units call (cl 13 writes its
  out-of-line copy, 70f9b0); MSVC 14.52 writes none, so the Normal link missed it. Under `GTA_PORT && _MSC_VER` (not
  clang, which has the existing `__attribute__((used))` form) a pointer with external linkage takes its address. No
  matching or Linux port build compiles it.
- `ide/README.md` rewritten for the two configurations, with Normal's inventory; README.md's and docs/workflow.md's
  mentions of the old configurations.

**Normal's inventory** (what the non-matching builds get from Python or asm/, and what Normal does instead):
- asm/: HASP4 (`asm/text`, `asm/text_ha`: nothing in `src/` calls it), the four `asm/data`/`asm/rdata` leaves
  (padding, no names), `asm/securom`: none linked. RenderWare's three `.asm` files: `GTA_PORT`'s C maths instead.
- config/aliases: the names they join have to agree in `src/`. #4834 (lk3, #4819, open) fixes the five Normal's link
  still missed (`CMessages::AddMessage`, `CAEMP3BankLoader`'s constructor and destructor, `CAudioFileWindowsMedia`'s
  constructor, `CPed::GetWantedLevel`, `anisotropySupported`): **Normal links once it lands**; with it merged in a
  scratch tree it linked with 0 errors.
- Libraries: libpng and zlib the releases' files (libpng's patches are x87 conversions equal to its casts); libjpeg
  the prepared copy. DirectX 9.0b's `d3dx9.lib`, Ogg Vorbis 1.0.1's `vorbisfile.lib`, EAX's `eax.lib` and QuickTime 6's
  `qtmlClient.lib` from `deps/` (Win32 only), with `legacy_stdio_definitions.lib` for MSVC 2015+, `/SAFESEH:NO`; the
  rest the Windows SDK's. Windows Media is `LoadLibrary`'d.
- Headers: the Windows SDK's first; DirectX 9.0b's after it (its `basetsd.h` ahead of the SDK breaks `winnt.h`'s
  `FILE_SEGMENT_ELEMENT`: C2061 on `PVOID64`, seen) and VS.NET 2002's Platform SDK after that, for
  `<prerelease/dsound.h>` and the other DirectX 8 headers the game's files name.
- The renderers: D3D9 only. OpenGL and Vulkan need every symbol of a driver renamed (llvm-objcopy), which a plain
  project can't do.

**On the user's laptop** (Visual Studio 2026 18.12.1, MSVC 14.52, Windows SDK 10.0.26100; `C:\gtasa-test\ide1`, with
#4834 merged into the copied `src/`): vs2025 Normal|Win32 built, 0 errors and about 550 warnings (C4838 narrowing in
braces, C5287 enum comparisons across types, C4805); its exe with `port/linux/tools/scene-hook.patch` applied (in
another copy) reached Grove Street at noon in 35 s, 106.6 fps, on the HD 630 (`game\gta_sa_ide1.exe`, removed after).
vs2025 Normal|x64 compiled every file; its link stops at the 32-bit-only libraries (46 names: `D3DXAssembleShader` and
six D3DX maths functions, `ov_*`, `EAXDirectSoundCreate8`, QuickTime's). At level 1 x64 also has 13 pointer
truncations (C4311) and 67 widenings (C4312, nearly all `RwRenderStateSet`'s value). vs2010's projects built in
Visual Studio 2026 with `/p:PlatformToolset=v145` up to the link, which wanted `legacy_stdio_definitions.lib` (not in
vs2010's list: VC10's C runtime has the old printf family).
With VC10 itself (deps/vc10's cl 16.00.40219 under wine, VS.NET 2002's Platform SDK standing in for VS2010's
Windows SDK 7.0A, the projects' flags and include order): all 531 files of the five projects compile. Its LINK misses
only #4834's five names and `EncodePointer`/`DecodePointer`, which VC10's LIBCMT imports from a newer `kernel32.lib`
than the 2002 stand-in's (SDK 7.0A has them), so vs2010's Normal|Win32 should build in VS2010 once #4834 lands
(untried in the IDE). VS2005 (VC8) isn't available to try.

**x64 (#4835) still needs:** an x64 D3DX9 (the June 2010 DirectX SDK or Microsoft's `Microsoft.DXSDK.D3DX` package,
with `d3dx9_43.dll`; or the maths in C and the shader assembler from elsewhere), an x64 Ogg Vorbis (libogg and
libvorbis from their releases, as projects of the solution), EAX off (`DirectSoundCreate8` under `GTA_PORT &&
_WIN64`), QuickTime off (`AudioFileQT.cpp` left out on x64), and the 13 truncations looked at. The first two are
downloads, for the user to approve.

**Gates** (Linux, the final tree): build.py `matches`; `build/gta_sa.exe` and `gta_sa_original.exe` 23343eaae1b8ec10…;
`build/gta_sa_normal.exe` = config/gta_sa_normal.sha256; try-func `--all` 0 failed; `build.py --nonmatching
--link-only` built; check-relocation 0 bytes differ with no pointer to explain them; `link7.py --nonmatching --check`
exit 0; `gen-ide.py --check` 0; check-build-tools 0 problems.

## Main merged in after #4838 (mg1)

#4838 (win4) landed first with GNU-ld-less fixes for the old five configurations. Kept: vc7.split_flags, the
count-windows fixes, check-relocation's GNU ld message, link7.py --nonmatching from a map that didn't match, and
Clean's extra files (the symbols files and LINK's PDB, whose name is link7.pdb_flags' 80-character one, not
`gta_sa.pdb`). Dropped: GTASA_LINK7, as Matching is always build.py --link7. Since #4826, a link of an IDE's objects
(--compiled) takes link/gta_sa.rsp, not the map, so ide.py checks for build/obj instead. ide/README.md is this PR's
rewrite with #4838's Windows 11 results folded in where they still apply (the Matching row, the MSVC build tools a
Makefile project needs, the error list, F5). Gates on the merge all pass; `ide.py build Matching` ends in
`doesn't match` (8 GTASA0002 errors, #3750) and `ide.py clean Matching` removed the long-named PDB.
