# 2026-12-03: isAlreadyRunning with an instance still exiting, under GTA_FIXES (#4894, fx3)

**Done:** PC's `isAlreadyRunning` (osw.cpp) finds another instance by its event, then by its window. When the event
exists and the window doesn't, which is the case while the other instance is exiting (its window is gone, the event
lasts until the process ends), it calls `SetForegroundWindow((HWND)PSGLOBAL(m_field0))`, and `RsGlobal.ps` is still
NULL then (psInitialize sets it, after this), so the second start crashes in WinMain. The original exe has the same
code. Under `GTA_FIXES` the second start now waits for the old one: it lets go of its own handle to the event and
tries again every 100 ms, up to 5 seconds. Once the event has gone the game starts; a window found meanwhile is
brought to the front and the game exits, as before; after 5 seconds with neither, it exits as already running. The
matching builds don't define `GTA_FIXES`, so nothing changes in them.

**Checked on the laptop** (clang `modern.py --link --opt`, with and without `--fixes`). A PowerShell script in the
user's session held the event `Grand theft auto San Andreas` with no window and started the game:
- without the fix it crashed, 0xC0000005, as rv17 saw (#4689);
- with the fix and the event held 3 s, it waited and then showed the selection dialog once the event was released;
- with the fix and the event held 10 s, it exited with code 0 after 5 s.
A real second start during the first one's exit didn't hit the gap: after the dialog's Exit, the window and the event
went about 20 ms apart, and the second process takes about 100 ms to reach `isAlreadyRunning`.

**Learned:**
- The Linux port doesn't compile osw.cpp (platform-units.cmake; osw_linux.cpp is its replacement), and osw_linux.cpp
  has no single-instance check, so the port doesn't have this path. The Windows clang and IDE builds compile osw.cpp
  and get the fix through `GTA_FIXES`.
- PowerShell passes `$null` as `""` to a `string` parameter of a P/Invoke, so `FindWindowA(class, $null)` never finds
  anything. Use `[NullString]::Value`.
- The clang -O2 exe (without `--fixes` and with it) crashed (0xC0000005) when it exited after a WM_CLOSE in the game,
  25 s after the dialog's OK. The window lasts until then, so a second start in that state finds it and exits normally. Not
  looked into further here.
