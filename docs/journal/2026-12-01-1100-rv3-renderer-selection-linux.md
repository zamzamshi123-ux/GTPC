# 2026-12-01: Linux port: the render queue's backend chosen at start-up, and PC's selection window on every start (rv3, #4685, #4686)

Part of #4682 (renderer options, non-matching builds only). Port code only, nothing in `src/`; the matching builds are
unchanged.

**Backends at run time (#4685).** A backend (RWMBR's render queue commands, its factories and its glue) is written as
the only one, under the shared names. CMake compiles each as a set; `port/linux/tools/prefix-backend.py` links the set
with `-r` and renames every global symbol it defines with the set's prefix (`objcopy --redefine-syms`), weak copies and
COMDAT groups included, so GL ES 2 and Vulkan (rv1's rq/vulkan, #4687) can sit in one executable with no change to
their sources. `rq/RQBackendTable.cpp`, compiled into each set, fills `rq/RQBackend.h`'s table; `rq/RQBackend.cpp`
dispatches the 18 entries the common code calls and gives `RenderQueue` the selected set's commands. The script
refuses a set that still refers to a dispatcher (an entry it lacks, which would recurse). `glue/rwmbr_os.cpp` was
split: the GL context, back buffer, swap and gamma-ramp draw went to `glue/rwmbr_gl.cpp` (GL ES 2's set), with
`PortRendererCreateContext`/`MakeCurrent`/`SwapVsync`/`GetGammaRamp` as rv1's split names them. `RQCaps` and
`RQMaxBones` moved to the common file. The window is made for Vulkan when the backend says so.

**The selection window (#4686).** `platform/select_dialog_sdl2.cpp` draws PC's "Device Selection" dialog in SDL2
software rendering (classic 3D colours, combo boxes, OK/EXIT, GNU Unifont 8x16 glyphs), before the game's window:
display, mode (PC's `Resolutions` labels) and renderer (OpenGL, Vulkan). Choices are saved in settings.ini
(`Renderer`, `Display`) and the menu's resolution (gta_sa.set). Key repeats only move in the lists (xdotool's held
keys cycled the focus twenty times).

**Vulkan wired in (after rv1's #4721).** rq/vulkan is its own set (`vk_`, a Vulkan window), linked when CMake finds
the Vulkan loader and shaderc (`GTASA_PORT_VULKAN` auto/on/off, replacing `GTASA_PORT_RENDERER=vulkan`): one
executable has both, and the window is made with `SDL_WINDOW_VULKAN` (and its drawable size read through
SDL_Vulkan) only when Vulkan is chosen. `RQCaps`/`RQMaxBones` stay in RenderQueue.cpp, as #4721 put them. The test copy
of GL ES 2's set is now "gles2test". With keys `Tab Tab Down Return` on Xvfb the dialog chose Vulkan, the trace showed
"render queue backend vulkan (Vulkan (rq/vulkan))" on lavapipe (Vulkan 1.4, llvmpipe), the game ran through its logos
(`vulkan-frame`), and settings.ini kept `Renderer=vulkan`.

**Checked earlier, before Vulkan was in** (all in bwrap, never on the desktop; the stub then was the test copy): the dialog on Xvfb (`dialog-renderer-open`, keys `Tab Tab Down
Return` chose the stub Vulkan: "render queue backend vulkan (GL ES 2's test copy standing for Vulkan)", and the game
ran to its menus on it); the next start offered Vulkan and 1280x1024 again (`dialog-remembered`); EXIT ended the game
before any state; the offscreen driver and a headless weston (Wayland) both drew the same dialog and the game ran on
GL ES 2 after it. The default build lists Vulkan greyed. The headless build builds and takes the saved choices.
