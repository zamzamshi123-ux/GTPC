# 2026-12-01: Linux port: the selection window ignores keys held from before it opened (lxa, #4686)

rv9 saw the port's start-up selection window (#4686, rv3's `select_dialog_sdl2.cpp`) not appear within 60 s on a
second start, after a first start had chosen Vulkan and saved `Renderer=vulkan`.

**Reproduced** with rv9's own flow (sandboxed: bwrap with its own `/dev`, empty `/run/udev`, no network, null sound;
Xvfb on a free display from :200): first start, nothing saved, `Tab Tab Down` and `Return` through `xdotool key
--window`; second start: no window. The second start's trace already said `selection: display 0, mode 1, renderer
vulkan`: the window had opened and closed at once. A debug print of its events (not committed) showed a `KEYDOWN`
of Return 30 ms after the focus came, with nobody pressing anything, and `SDL_GetKeyboardState` saying Return was down
from the first event on.

**Cause.** The X server kept Return down. xdotool sent the first start's Return press to the focused dialog through
XTEST; the dialog took OK on the press and closed, and the release went to a window that was gone, so it never reached
the server. When the next window got the focus, SDL reconciled its keyboard with the server's (Return down) and sent a
`KEYDOWN`, which the dialog took as OK. With `xdotool keyup Return` before the second start, the window shows; with
the first start chosen through `GTASA_PORT_SELECT=ok` (no key), it shows too, for Vulkan and GL ES 2 saved alike, and
when the first process is still running. Neither the saved renderer nor a lock is involved.

The same happens without a test tool: a key still held from what started the game (the Enter that ran it in a
terminal) is sent to the window as it gains the focus. A Win32 dialog, as PC's is, gets no `WM_KEYDOWN` for a key
pressed before it had the focus.

**Fix** (`port/linux/platform/select_dialog_sdl2.cpp`, port only): the keys down when the window opens or gains the
focus are marked held; a `KEYDOWN` of a held key is ignored, and its `KEYUP` clears the mark, so the next press counts.

**Checked**, rv9's four-start flow again: the window shows on all four starts (it showed on the first only before),
Vulkan and then GL ES 2 chosen and saved. On a start where the server still holds Return down, the test's next Return
press only releases it (the window stays until a second press), which is the stuck key's own doing.
