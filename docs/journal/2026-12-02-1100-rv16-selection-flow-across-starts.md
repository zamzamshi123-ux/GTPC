# 2026-12-02: the selection window's flow across starts, the same in the clang Windows exe and the Linux port (rv16, #4686)

Part of #4682 (renderer options), rv14's leftover from #4732: does the start-up selection window remember and offer
the last renderer and mode, what does it do with a renderer that failed last time, and do the clang Windows exe and
the Linux port behave the same. Non-matching code only: osw.cpp's renderer choice is under `NONMATCHING`, the
dialog's extra control is in gta_sa.rc's `NONMATCHING` copy of resource 104, and the rest is port code
(`port/linux`, `tools/modernrender.py`'s dispatcher). The matching exes are unchanged.

**What each did before.**
- Both remembered the renderer (registry / settings.ini `Renderer`), the adapter or display, and the mode (the
  menu's resolution in gta_sa.set), and offered them at the next start.
- The port, after #4749 and the user's ruling (no other renderer in the place of one that can't start): a failed
  renderer is said in a message box, stays chosen, and the next window shows the reason under the lists
  (`RendererNote`).
- The clang exe still did #4726's: a renderer failing in RwEngineOpen switched the saved renderer to D3D9 with a
  message; a failure later (RwEngineSetVideoMode, RwEngineStart) said nothing; the next dialog said nothing either.
- Neither noticed a start that crashed while its renderer was starting (the user's report in #4745 was a crash with
  Vulkan).

**Changes.**
- osw.cpp (NONMATCHING): `RendererStartFailed` keeps the renderer chosen, writes `RendererNote` ("Vulkan didn't
  start: \<reason\>", the reason from RWMBR's `PortRendererFailure` through the dispatcher's new
  `PortRenderSetFailure`, D3D9 gives none) and shows the message after the game's window is gone, which could cover
  it. MainWndProc's WM_DESTROY posts WM_QUIT, which ends a message box before it shows, so that is taken off the
  queue first (the first try showed nothing: the process just ended). A failure counts once psSelectDevice took the dialog's OK (`deviceSelected`),
  or when RenderWare never reached psSelectDevice; EXIT and the restart for another renderer don't.
  `RendererStarted` clears the note. `ShowRendererNote` shows control 1007 under the lists when there's a note and
  grows the dialog by it, as the port's window grows.
- `RendererStarting`, both builds: the renderer being started, written before RenderWare opens it and cleared once it
  runs or has said why not; the exe clears it while its dialog is up (a game ended in the dialog is no crash). Still
  there at the next start, the window says "\<renderer\> stopped the game while starting (a crash in its driver?)".
- render_null.cpp (Windows only): RWMBR's subsystem name, the exe dialog's first list, is the API ("Vulkan" under
  Vulkan, not "OpenGL").

**A bug found on the way.** The first build of `ReadRendererNote` formatted the crash note with `rwsprintf`, which is
RenderWare's and doesn't exist before RwEngineInit: the exe crashed (read at 0xf0) on any start that found
`RendererStarting` set. The note's formatting uses the CRT's `sprintf` now.

**Checked** (scratch scripts, not committed):
- clang exe (`modern.py --link`, GL ES + Vulkan headers and the SPIR-V table) under wine, own Xvfb on :200+, one prefix
  for five starts, wine's Vulkan on lavapipe: first start offers D3D9 and 800x600x32; Tab Down Tab Down Down Return
  chose 1024x768 and Vulkan, the process restarted into Vulkan and played the intro full screen at 1024x768; the
  registry had Renderer=vulkan, an empty note and marker. The next start's dialog offered Vulkan and 1024x768. With
  `VK_DRIVER_FILES` pointing at a missing file, Vulkan's start failed ("the Vulkan drivers lack the window's surface
  extensions ... VK_ERROR_EXTENSION_NOT_PRESENT"): the note was saved and Renderer stayed vulkan; the next dialog
  showed the note under the lists with Vulkan chosen, OpenGL chosen there restarted into OpenGL, which ran and cleared
  the note. The failure's message box was seen in a separate run (the reason and "It stays chosen ..."). With
  `RendererStarting`=opengl set by hand, the next start's dialog said "OpenGL stopped the game while
  starting".
- Linux port (`nix-shell --pure nix/linux-port-shell.nix`, `-DGTASA_PORT_VULKAN=on`) in bwrap on Xvfb: the same
  steps through the SDL window (keys Tab Down Tab Down Return chose 1024x768 and Vulkan, which ran; the next window
  offered both; Vulkan with no driver exited 1 with the note; the next window showed it, Vulkan chosen; OpenGL chosen
  with keys ran). The crash: the game killed by SIGKILL the moment settings.ini said `RendererStarting=vulkan`; the
  next window said "Vulkan stopped the game while starting (a crash in its driver?)".

**Not done here.** Real Windows (the laptop is not to be used for this), and the cl 13 non-matching exe, which keeps
PC's dialog (osw.cpp matches there, so it is compiled without NONMATCHING).
