# 2026-12-03: the exit crash after a WM_CLOSE during the movies is PC's own, fixed under GTA_FIXES (#4910, fx4)

**Cause:** WinMain calls `AudioEngine.Shutdown()` at every exit, but `CAudioEngine::Initialise` runs only at
`GS_INIT_ONCE` (`CGame::InitialiseCoreDataAfterRW`), after the logo and intro movies. A WM_CLOSE 25 s after the
selection dialog's OK lands in the intro movie, so `Shutdown` runs with the audio never initialised: its two
`ReportFrontendAudioEvent` calls reach `CAEFrontendAudioEntity::AddAudioEvent`, which reads
`m_pAudioEventVolumes[AudioEvent]` with `m_pAudioEventVolumes` still NULL (event 0x24, so a read of address 0x24).

**Evidence** (laptop, close.ps1: start, OK the dialog, WM_CLOSE after 25 s; cdb -cf with an `sxe av` that logs `r` and
`kv`, lld-link's PDB beside the exe):
- clang -O2 (`modern.py --link --opt`): 0xC0000005 at `CAEFrontendAudioEntity::AddAudioEvent+0x28`
  (`movsx ecx,byte ptr [ecx+eax]`, ecx 0, eax 24h), from `CAudioEngine::Shutdown+0x4f`, from `WinMain+0x1022`.
- the matching exe (build/gta_sa.exe, 23343eaa): the same, at 4dd5a3 (`AddAudioEvent+0x103`, `movsx edx,byte ptr
  [ecx+eax]`, ecx 0, eax 24h), returning to 507d2e (`CAudioEngine::Shutdown+0x7e`) and 748e7a (`WinMain@16+0x76a`).
- the vs2025 Win32 Normal exe (MSVC, ide6's build): exits with 0xC0000005 the same way.
So it's PC's code, not the port's: under `GTA_FIXES`.

**Fix:** `CAudioEngine::Shutdown` returns at once when `CAEAudioEntity::m_pAudioEventVolumes` is NULL: set only by
`Initialise` and cleared by `Shutdown`, it says whether Initialise got as far as anything the shutdown would release.
The matching builds don't define `GTA_FIXES` (gates below unchanged).

**Checked:** `modern.py --link --opt --fixes`, WM_CLOSE 25 s after OK: exit code 0, twice; at 70 s (still in the
intro movie) 0, where the exe without the fix still crashes. At 150 s (the menu, audio initialised) both exit with 0,
so the shutdown still runs once there's something to shut down.

**Learned:**
- Passing cdb's commands with `-c` through PowerShell's Start-Process loses the quoting; `-cf <file>` with one command
  per line works (`sxd ibp`, `sxe -c "..." -c2 "..." av`, `g`).
- The matching exe shows no selection dialog on this laptop (straight to its window); the clang and vs2025 exes do.
- The ide6 vs2025 Win32 exe imports OpenAL32.dll: it needs the DLL beside it (copied into game-clang for the run,
  removed after).
