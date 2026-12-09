# #147: ControllerConfig.cpp

Everything in Android's file carried over, minus the 123 touch widgets, so PC has 59 actions. The joystick state is two `DIJOYSTATE2`,
where Android has two ints, and `GetIsKeyboardKeyDown`, `GetIsKeyboardKeyJustDown` and `gtaTranslateShiftKey`'s call came from the asm, as Android's
go through its touch library. 55 of the 58 functions match (`sub_531fc0` is `FindImmediateDetectionRange`, which is #148's).

The source is in the binary's order, as that's how the functions were found to line up. Three are drafts, each with a `jmp` inside it in
`deps/game/gta_sa.exe`, so they're rewritten code: `SetMouseButtonAssociatedWithAction` (a swapped SIB byte), `ReinitControls` (seven nops
of padding) and `GetControllerSettingTextKeyBoard` (a byte kept on the stack). The last took about ten tries before that check,
which should come first: it's a quick look at the cracked exe.

FAKEMATCH: #841 (`LoadSettings`), #842 (`GetFirstKeyboardControllerText`). `messages.cpp` still has its own stub of the class, which can
now include `controllerconfig.h`.
