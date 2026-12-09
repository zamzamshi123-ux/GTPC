# 2026-11-30: Linux port: only game controllers as pads, hot-plug, sandboxed xvfb-check (lx20, #4644, #4641)

**Done:**

- #4644: `window_sdl2.cpp`'s `PortPadEnumerate` offers a joystick to PC's pad code only if it is one
  `DI8DEVCLASS_GAMECTRL` would give: SDL has a game controller mapping for it (`SDL_IsGameController`), or SDL knows
  it as a game device (`SDL_JoystickGetDeviceType` not `SDL_JOYSTICK_TYPE_UNKNOWN`: gamepad, wheel, arcade or flight
  stick, throttle, dance pad, guitar, drum kit). A keyboard's or mouse's HID control interface (the user's ZSA ErgoDox
  EZ "System Control", 3297:4976, which was pad 0 and skipped the movies) is of unknown type with no mapping, and is
  skipped with an `SDL2: skipped joystick N, <name> (<vid:pid>, type <type>): <why>` line. Each pad offered is logged
  with its type.
- #4641, per the user's ruling: SDL's `SDL_JOYDEVICEREMOVED` for a pad, or `SDL_JOYDEVICEADDED` for a game controller
  that isn't a pad yet (the events SDL sends at start for the devices already there are ignored), become a new
  `PORT_EVENT_PADS_CHANGED`. `osw_linux.cpp`'s `ReenumeratePads` releases PC's two pad devices, runs `diPadInit` again
  (osw.cpp's `diPadEnum` counter moved from a function static to file scope so the enumeration starts from pad 0), then
  `ReloadSavedPadBindings` reads `gta_sa.set` with `ControlsManager.LoadSettings`, as WinMain does after `diPadInit`,
  and keeps only its `JOY_STICK` column (keys and mouse stay as they are in memory). A file with no joypad binding at
  all (saved while no pad was ever plugged in) leaves `InitDefaultControlConfigJoyPad`'s defaults, so a pad plugged in
  later isn't left with nothing bound. The joystick states are cleared (no button held over from a pad that's gone).
- The test pad hook: `$GTASA_PORT_TEST_PAD`'s file also takes `detach`, `attach` and `attach <SDL joystick type>`, and
  `$GTASA_PORT_TEST_PAD_EXTRA=unknown,...` attaches virtual joysticks of those types at start (19 buttons, an axis and
  a hat, as the keyboard interface had). Still only virtual devices with the hook set.
- `port/linux/tools/xvfb-check.py` runs the game in `bwrap --dev-bind / / --dev /dev --tmpfs /run/udev
  --die-with-parent` by default (`--no-sandbox` to opt out), sends its SIGTERM/SIGABRT to the game inside the sandbox
  rather than to bwrap, and sets `ALSOFT_DRIVERS=null` unless `--env` overrides it.
- Nothing in `src/` changed; docs/linux-port.md's Input section and the `xvfb-check.py` paragraph describe it.

**Verified** on Xvfb, the game in the bwrap sandbox (no `/dev/input`, no udev), `ALSOFT_DRIVERS=null`, with
`GTASA_PORT_TEST_PAD_EXTRA=unknown` plus the virtual game controller, after merging lx19's movies (#4643):

- the unknown-type joystick (attached first, so SDL's joystick 0) was skipped and the game controller became pad 0;
  the Logo movie played to its end (15.4 s) instead of being skipped;
- in game the pad pedalled the BMX; Options > Controller Setup > Redefine Controls > Foot Controls: FIRE redefined to
  the pad's R1 (JOY8; the default is JOY1), which saved gta_sa.set;
- `detach`: "a pad was unplugged", "0 attached"; `attach`: "GTASA_PORT_TEST_PAD plugged in", the unknown joystick
  skipped again, pad 0 the controller, "the joypad bindings saved in gta_sa.set", "1 attached"; Foot Controls then
  still listed FIRE as JOY8, and back in the game the re-attached pad pedalled the BMX again (the help text names
  JOY3 for the brake, the joypad's).
- `xvfb-check.py` (sandboxed by default) with the two virtual devices: the same skip and pad lines, the window
  viewable, the game ended 0 on its SIGTERM.

**Left:** a real joystick that SDL neither maps nor types (an old generic HID joystick) is skipped now; an
`SDL_GAMECONTROLLERCONFIG` mapping makes it a pad. The real ErgoDox interface wasn't tried (tests never open real
devices): SDL should give it as of unknown type with no mapping (its vendor is in none of SDL's wheel, flight stick or
throttle lists, and a System Control interface has no gamepad buttons for SDL's automatic Linux mapping); the
`SDL2: skipped joystick` line in a normal run on the user's machine will confirm it.
