# 2026-11-30: Linux port: keyboard, relative mouse and pads through PC's own DirectInput code (lx18, #4461)

**Done:**

- `port/linux/include/prerelease/dinput.h` now declares the DirectInput 8 subset PC's input code calls
  (`DirectInput8Create`, `IDirectInput8A::CreateDevice`/`EnumDevices`, the device's `SetDataFormat`,
  `SetCooperativeLevel`, `Acquire`/`Unacquire`, `Poll`, `GetDeviceState`, `GetCapabilities`, `GetObjectInfo`,
  `Get`/`SetProperty` with `DIPROP_RANGE` and `DIPROP_VIDPID`), and the new `port/linux/platform/dinput_port.cpp`
  implements it on the window layer, as lx14 did DirectSound on OpenAL.
- `osw_linux.cpp` now runs osw.cpp's input code as it is: `unused_DiCreate8`, `DInput_InitMouseDevice`,
  `DInput8_GetMouseState`, `DIReleaseMouse`, `diPadInit`, `initPads`, `diPadEnum`, `diPadSetRanges`, `CapturePad`
  (copied from src/Game/win/osw.cpp; only `GetModuleHandleA(NULL)` became `NULL`), set up in `main` as WinMain does.
  The hand-written mouse device and the empty `CapturePad` are gone.
- The mouse: the exclusive cooperative level PC takes in play (`CMenuManager`'s exit in a full-screen mode) is SDL's
  relative mode while acquired; the menus' non-exclusive one leaves the cursor free. The system cursor is hidden over
  the window as `WM_SETCURSOR`/`WM_ACTIVATE` hide it. In a full-screen window the menu's mouse position is mapped
  from the window to the mode's size through the renderer's scaled rectangle (and `SetCursorPos` back).
- Pads (`window_sdl2.cpp`, `platform.h`'s `PortPad*`): SDL game controllers are given as the PS2-pad-on-an-adapter
  layout PC's defaults and menus name (1 circle, 2 cross, 3 square, 4 triangle, 5/6 L2/R2 from the triggers, 7/8
  L1/R1, 9 select, 10/11 L3/R3, 12 start, 13-16 the d-pad; right stick on Z/Rz, the axes `CapturePad` reads); other
  joysticks as SDL has them. Headless: no pads.
- SDL's text input is stopped (the game reads keys, not `WM_CHAR`), so an input method can't take keys.
- `$GTASA_PORT_TEST_PAD=<FIFO>`: an SDL virtual game controller driven by `axis`/`button` lines, and then only
  virtual pads are enumerated.
- Nothing in `src/` changed. docs/linux-port.md: a new [Input] section, the platform table, phase 4.

**Verified** on Xvfb (`SDL_VIDEODRIVER=x11`, `ALSOFT_DRIVERS=null`, `GTASA_PORT_WINDOWED`), the game in a `bwrap`
sandbox with its own `/dev` and no `/run/udev`, so no real input device could be seen or opened:

- keyboard through XTEST: the main menu (Start Game, New Game), the cutscene skipped, W pedals the BMX, D steers,
  F gets off, W walks, Esc opens the pause menu;
- mouse: "mouse relative (DirectInput exclusive)" logged on leaving the menu, "free" on opening it again; xdotool
  relative moves turned and pitched the camera in play and moved the menu's selection;
- the virtual pad: enumerated by `diPadEnum` (16 buttons, axes X/Y/Z/Rz), cross pedals, left stick steers and walks,
  right stick turns the camera, triangle gets off the bike;
- Options > Controller Setup offers JOYPAD, Redefine Controls lists the JOY1-16 defaults, and redefining FIRE took the
  pad's right shoulder as JOY8.
- the headless build links and runs 1,500 frames into the game.

**Left:** pads plugged in after start aren't seen until the next start (PC enumerates once in WinMain); force
feedback (PC has none for DirectInput pads).
