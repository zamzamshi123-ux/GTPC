# 2026-11-11: HandleKeyDown and HandleKeyUp

**Done.** `HandleKeyDown` (743df0) and `HandleKeyUp` (7443c0), PC's keyboard handlers that KeyboardHandler calls, match
in win/event.cpp, reversed from the asm (Android has neither). Each key code from the skeleton goes into its field of
`CPad::TempKeyState` (F1 to F12 into `kFunc[c - rsF1]`, anything under 255 into `kAscii[c]`), and with
`CPad::m_bMapPadOneToPadTwo` set, letter keys drive pad two's `PCTempKeyState` (the right Shift and Ctrl are its L3 and R3).
The jump tables were mapped to fields with a script over the asm: each `rs` code goes to the field of its own name.

**Learned.** The `push ebx; mov bl, [m_bMapPadOneToPadTwo]; test bl, bl; pop ebx` in HandleKeyDown, which looks like
something patched in, is cl's own output from a plain `if (CPad::m_bMapPadOneToPadTwo)`. HandleKeyUp's pairs that share
a body only matched as separate `if`s that each return
(docs/symptoms/2026-11-11-0403-two-ifs-with-the-same-body-and-a-return-are-the-merged-or.md).

**Next.** The rest of the PC input and menu code still in asm is drafts.
