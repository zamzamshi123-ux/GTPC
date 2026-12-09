# 2026-12-04: the test pad's cross on a locked Mac (#4666)

**Done.** Looked into why the front end didn't take the virtual pad's south button (cross) as Return in mac1's run on
the user's Mac, while the test pad's Return keys worked. The mapping is fine. SDL's mapping of the virtual pad on macOS
(sdl2-compat 2.32.74 on SDL3) is `a:b0,b:b1,x:b2,y:b3,...`, the same as on Linux. Its south button is DirectInput's
button 2 in the port's PlayStation 2 layout, and `UpdateJoyInConfigMenus_ButtonDown` makes that `ButtonCross`, which
the menu takes. With the Mac's screen unlocked, the game's window had focus and three crosses took it from the menu
into a new game (state 9).

**Learned.** SDL drops a pad's button presses while none of the app's windows has keyboard focus
(`SDL_HINT_JOYSTICK_ALLOW_BACKGROUND_EVENTS` is off by default), and mac1's run was on a locked screen. A small SDL
program on the Mac, with a hidden window and no focus, read no presses from the same virtual pad, and read them all
with the hint on. The test pad's `key` lines are pushed as SDL events, so they arrive with or without focus.

**Decided.** The test pads turn the hint on (`$GTASA_PORT_TEST_PAD` set). Players keep SDL's default, which is PC's
behaviour: its `DISCL_FOREGROUND` pads read nothing in the background. This is not a game fix, so it has no wiki
entry.
