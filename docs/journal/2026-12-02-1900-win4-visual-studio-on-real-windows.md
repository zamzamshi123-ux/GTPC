# 2026-12-02: the IDE projects in Visual Studio 2026 on real Windows, and the gates there (win4, #4713)

Follows win2 (#4830, the clang exe) and win3 (#4837, `build.py --link7`) on the user's Windows 11 laptop (Spanish
locale, no MSYS2), over ssh, with what the user approved on 2026-12-02.

**Installed:**
- `pefile` 2024.8.26 in win3's venv (`C:\gtasa-test\tools\pyenv`), `pip install --no-cache-dir --only-binary :all:
  --require-hashes` with PyPI's sha256 of `pefile-2024.8.26-py3-none-any.whl` (`76f8b485...7c6f`).
- Visual Studio Community 2026 (18.12.1), the bootstrapper from `aka.ms/vs/stable/vs_community.exe` (Authenticode:
  valid, Microsoft Corporation), `--installPath C:\gtasa-test\tools\vs --add
  Microsoft.VisualStudio.Workload.NativeDesktop --quiet --wait --norestart --nocache`, then `modify --add
  Microsoft.VisualStudio.Component.VC.Tools.x86.x64` (MSVC 14.52): 4.2 GB in its folder. Elsewhere: the shared
  installer in `Program Files (x86)\Microsoft Visual Studio\Installer` updated (the user's Visual Studio 2022 17.11
  stays as it was), 43 MB of package manifests in `ProgramData\Microsoft\VisualStudio`, `%LOCALAPPDATA%\Microsoft\
  VisualStudio\18.0_*` and `Documents\Visual Studio 18` (its settings). The laptop already had Visual Studio 2022
  with C++; VS 2005 and 2010 aren't downloadable from Microsoft without a subscription.

**The gates on Windows** (`C:\gtasa-test\repo`, origin/main, with Linux's matching `build\` copied, as a matching
exe needs GNU ld until #3736, and `deps\compact\gta_sa_compact.exe`): `try-func.py --all` 0 failed (53 s);
`count-windows.py --shifts -2:2 --check` the same windows as Linux (two wider than the file, as on Linux) once fixed;
`gen-ide.py --check` 0; `build.py --link7` the same `f266d2df...` as win3's; `build.py --link7 --nonmatching
--link-only` built. `check-relocation.py` and `link7.py --nonmatching --check` need GNU ld (the moved link, and
`build.py --nonmatching`'s).

**Found and fixed:**
- `try-func.py`, `il-dump.py` and `dual.py` split `--flags` with `shlex.split`, which drops backslashes:
  `/FIC:\gtasa-test\...\pad2.h` became `/FIC:gtasa-test...pad2.h`, so on Windows every shifted run of
  `count-windows.py` failed in the precompiled header and every window read `-0 +0`. `vc7.split_flags` keeps them;
  count-windows quotes its pad's path, and says when try-func failed instead of counting it a narrow window.
- `count-windows.py --shifts -2:2` (verify.yml's spelling) is an argparse error on Python 3.10 (`expected one
  argument`): it's read as `--shifts=-2:2` now.
- `check-relocation.py` without GNU ld was a `FileNotFoundError` traceback; it says ld is missing now.
- With no GNU ld there was no way to a map, so NormalX32, Modern and ModernOpt couldn't be built from the IDE at all:
  `GTASA_LINK7=1` makes ide.py's Compact and NormalMatching `build.py --link7` (ending in `doesn't match`, #3750), and
  `link7.py --nonmatching` takes a map from a build that didn't match (only the objects' order is read: the
  NormalX32 exe from that map is the one from the matching map's but for 20 bytes of time stamp and GUID).
- Clean left the symbols files and LINK's PDBs; it removes them now.

**Visual Studio 2026:** with only the workload's required components, every configuration stopped at `MSB4019`
(`Microsoft.VCToolsVersion.VC.14.52.props`): an NMake project needs the MSVC build tools installed, though it doesn't
use them (ide/README.md says so now). Then `msbuild` and `devenv /build` of `ide\vs2025\gtasa.sln`: Compact and
NormalMatching `GTASA0007` without ld, LINK 7.0's link with `GTASA_LINK7=1` (an error per function out of place, on
its file); NormalX32, Modern and ModernOpt built (Modern with #4830's fixes merged in a scratch tree); Clean of each.
A deliberate error in a scratch copy's `pickups.cpp` was `pickups.cpp(2013): error C2065` (NormalX32) and
`pickups.cpp(2013,27): error : use of undeclared identifier` (Modern) in MSBuild's list. `ide\vs2010\gtasa.sln`
built NormalX32 and Modern in Visual Studio 2026; vs2005's `.vcproj` doesn't load. The user's VS 2022 `msbuild`
built vs2025's NormalX32.

**F5:** a PowerShell script in the user's session (a one-off `/it` task, deleted after) started Visual Studio 2026 on
the solution, chose Modern, set a breakpoint on WinMain's first statement and ran `Debugger.Go`: Visual Studio built
the project and stopped there, with the source, call stack and locals from lld-link's PDB (screenshot checked), then
was stopped. The user's `GTA San Andreas User Files` and registry key weren't touched (the run stops before
WinMain's first call). Started from the exe alone, its working directory isn't the game's and the loader stops at
`vorbisfile.dll`.

**After main's #4826:** its `--check-response` (run by `link7.py --nonmatching --check`) derived `/LIBPATH:` from
the link's response file by dropping the first two characters of a Windows path, which #4837 had since quoted
(`/LIBPATH:"Z:\...\crt"`), so the derived line came out as `..\..\:\...\crt"` against the checked-in `crt`. main
itself had the two together without a gates run; derive_response now strips the quotes first.
