# 2026-12-03: #4821 (lk13) VS2005's Matching runs the original tools as VCBuild custom build steps

**Asked:** make ide/vs2005's Matching build like vs2002 now does (#4879): gen-ide.py's `matching_steps` as per-file
custom build steps (cl 13, VC6, ML, RC from deps/, with the per-unit precompiled headers), LIB and LINK on link/'s
response files, then postlink.exe and `securom.py --apply`; Normal unchanged; verify with real VCBuild if possible.

**Done** (`tools/gen-ide.py`'s `vs2005_matching`):
- Every command is matching.targets' own (`matching_steps`, its `$(Gtasa...)` names expanded by `expanded()` from
  `MATCHING_TOOLS` and `matching_flags()`, which matching.targets now writes its properties from too), run from the
  root with deps/'s `INCLUDE` set in the step (`LIB` too for LIB and LINK).
- Each project with files of the build gets a Matching configuration of type Utility (10): renderware (VC6 units, ML
  for its 3 `.asm`), libpng (VC6 of `ide\libpng-1.0.12`'s 14 members, files added and excluded from Normal), zlib (11),
  libjpeg (cl 13, 36), gtasa (the `/Yc` units incl. `ide\vs2002\precompiled_*.cpp`, every game unit with the `.pch` as
  an additional dependency, asm/'s two files, RC, the patcher's cl 13 + LINK, LIB on each `link\lib\*.rsp`, LINK on
  `link\gta_sa.rsp`), and gtasa's post-build event: copy the normal exe, patcher, securom.py --apply, copy the compact
  exe. Each project's pre-build event makes its output folders. The solution's Matching now builds those five.
- vs2002's archive/link/post-build lines factored into `archive_commands`, `archive_step`, `link_step`,
  `compact_passes` (vs2002's output unchanged).
- **Retired:** `tools/ide.py` and `ide/ide.cmd`, which only vs2005's NMake project ran (tools/README.md row, build.py
  and check-build-tools.py comments).

**Verified with VS2005's own VCBuild** on the laptop. Installed (user's standing approval for any Visual Studio): Visual
C++ 2005 Express from Microsoft's `https://download.microsoft.com/download/A/9/1/A91D6B2B-A798-47DF-9C7E-A97854B7DD18/VC.iso`
(sha256 5ae700d0...). The normal install failed (1603: its GAC assemblies need .NET Framework 2.0, which Windows 11
hasn't enabled; rolled back), so `msiexec /a vcsetup.msi TARGETDIR=C:\gtasa-test\tools\vs2005` extracted it;
`vcbuild.exe` 8.00.50727 runs from there unregistered. Findings:
- VCBuild orders a project's file steps by outputs and dependencies (each `/Yc` unit just before its first user,
  LIB after its objects, LINK after the archives), not by file order.
- **VCBuild 8 never runs a Utility configuration's project-level custom build step** (first try: LIB+LINK as gtasa's
  project step were silently skipped; three one-line test projects confirmed it, post-build events run). Hence LIB and
  LINK are file steps on the response files. vs2002's renderware and gtasa use the project step: untried in VS.NET
  2002, worth checking there.
- File steps run one at a time; `/M4` runs the four library projects at once (no `/FD`, so no shared vc70.idb).
- From nothing: 2:58 serial, 1:55-2:09 with /M4 (3 runs); one earlier /M4 run skipped one RenderWare step
  (babinfrm.c) and LIB failed LNK1181, not reproduced. Nothing changed 4 s; Timer.cpp touched 6 s; babinfrm.c touched
  7 s (its unit, LIB rwcore + rwcore-again, LINK). Headers aren't dependencies (Rebuild after a header change).
  `/clean` removes the steps' outputs.
- `build\gta_sa.exe` sha256 23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419 every run.

The last tree differs from the one built there only by `build\postlink\postlink.obj` as a second output of the
patcher's step (so Clean removes it) and the docs: its build from nothing on the laptop was stopped at once, as the
user had started the game there.

**Left:** VS2005's IDE (VCExpress needs .NET 2.0) and Normal with VC8 untried; vs2002's project-level steps (above);
the post-build event reruns the SecuROM pass at every build.
