# 2026-12-01: the clang Windows exe: PC's selection dialog on every start, with the renderer's list (rv3, #4686, #4685)

Part of #4682 (renderer options, non-matching builds only), after rv2's #4715 (modern.py --link).

**What.** osw.cpp, under `#if defined(NONMATCHING)` only: psSelectDevice shows the device selection dialog on every
start (PC: only with more than one adapter; `bMultipleMonitors` keeps PC's meaning), preselecting the saved adapter
(registry `Adapter`), the menu's resolution (800x600x32 on a first start, as psSelectDevice picks without the
dialog) and the saved renderer (registry `Renderer`); on OK it saves them, and the
mode as the menu's resolution (gta_sa.set). The dialog gets a third list, 1003 (`RendererList`, `RendererChanged`):
Direct3D 9, OpenGL and Vulkan, the last two "(not in this build)" until the Windows build links RWMBR's backends
(choosing one beeps and goes back). gta_sa.rc has a NONMATCHING copy of resource 104, 24 units taller, with the list
and a "Renderer:" label; `build.py`'s `compile_resources(nonmatching=True)` compiles it with `rc /d NONMATCHING` into
build/rsrc-nonmatching/, which modernlink.py links. The matching builds compile the script as before (same .res).

**Not in the cl 13 non-matching build.** Every function of osw.cpp matches, so build.py --nonmatching compiles it as
the matching build does (NONMATCHING is defined only in files with something not matching): that exe keeps PC's
dialog and behaviour, and links PC's resources. Making it show the dialog would need a per-file define.

**Checked** under wine (a fresh prefix in the scratchpad, its own Xvfb, ALSA null): the clang exe opens the dialog
with the renderer's list (800x600x32 preselected), Tab Down Return chose 1024x768 and started the game on D3D9 (the
NVIDIA logo drawn), the registry had `Renderer`=d3d9 and `Adapter`=0 after it, and the next start's dialog offered
1024x768 again.
