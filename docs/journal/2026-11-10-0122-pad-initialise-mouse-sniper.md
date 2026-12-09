# CPad::Initialise, GetMouseSetUp, LittleTest and three drafts (#38)

**Done:** `CPad::Initialise` (`541d90`, Android's, with `Pads[C].Mode = 0` for the pad id), `LittleTest` (`541330`,
Android's; its static is the asm's `testShit`) and `CMousePointerStateHelper::GetMouseSetUp` (`53f2d0`, reversed: it
initialises the mouse if `PSGLOBAL(m_field1c)` is NULL, then sets the buttons from DirectInput's `dwButtons`, falling
through from 3-8 to 2 to 1, and both wheel flags when `dwAxes` is 3) match. Drafts: `CPad::ResetAverageWeapon` (`541290`)
and `SniperModeLookLeftRight` / `UpDown` (`540bd0`, `540cc0`), each saying what differs.

**Header:** Pad.h gains `m_bDebugCamPCOn`, which `Initialise` needs. As the 2026-11-09 entry found, that alone moves
Stats.cpp's `ConstructStatLine` (#1259's pad): `build.py` here says 3 bytes differ, at file offsets `0x15a40f`, `0x15a415`
and `0x15a433` (`55b00f`, in `ConstructStatLine`). With the drafts' three declarations (`ResetAverageWeapon`,
`bSniperAllowMovement`, `bSniperAimWithRightStick`) outside `#ifdef NONMATCHING` the build matches again, and that copy
passed all four checks; they're inside it, as the rule says, so the pad needs re-tuning.

**Learned:** `ResetAverageWeapon` is `GetWeapon(NULL)` inlined: it matches with `/d2inlT400`, and the logging compiler
scores the call `weighted=79` against `inlT=74`. The sniper functions are the shape of the `AimWeapon` drafts, and
`CMaths::Abs` gives both the `fxch st(1)` pair before `fcompp` and the float compare with 35.0 that `fabs` didn't (it
compares a double); the stick tests are two `if`s, one per `bSniperAllowMovement` arm, which cl merges partly as the
original does. What's left is the 16-bit `return 0`.

**Next:** for the sniper drafts, what makes the dead zone's `return 0` come out as `xor eax, eax`; that may also be what
the `AimWeapon` drafts need (`CMaths::Abs` instead of `fabs` is worth trying there).
