# win/event.cpp's KeyboardHandler and PadHandler (#331)

**Done:** `KeyboardHandler` (744880) and `PadHandler` (7449f0) match in win/event.cpp, as `static` functions, which is
where Android has `PadHandler` (functions.csv files them under WeaponInfo.cpp). `KeyboardHandler` is PC's: a switch on
`rsKEYDOWN`/`rsKEYUP` calling `HandleKeyDown` and `HandleKeyUp` (still in asm) with the standard convention.
`PadHandler` tail-jumps to `HandlePadButtonDown` and `HandlePadButtonUp` with `pPadID` in `eax`, which cl only does for
`static` functions defined in the same file, so both helpers are written there too, from Android's `HandlePadDown` and
`HandlePadUp` with PC's extra tests (the menu flag at `FrontEndMenuManager + 0x5c`, pad one mapped to pad two, and in
`Up` a fixed or fly-by camera).

**Drafts:** the two helpers, outside `#ifdef NONMATCHING` (symptoms, `a-draft-a-matching-function-needs-stays-out-of-
nonmatching`). Each is off only in where the `PadID = 0` else goes: the original lays it out after the loop and jumps
back. The loop matched once the button was written `JoyButtonPressed = NO_JOYBUTTONS; if (state == true) ... = n + 1;`,
where Android's ternary gave `setne`/`dec`/`and`.

**Next:** the helpers' else, then `HandleKeyDown` (743df0) and `HandleKeyUp` (7443c0), which are patched.
