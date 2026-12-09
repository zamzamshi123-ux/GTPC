# A local for a value the original reads again folds its range test into one unsigned compare

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: locals

**Symptom:** the original tests a value against both ends of a range with two signed branches, `test eax, eax; jl` and
`cmp eax, 0FFh; jg`, and keeps a byte copy of it in the frame (`mov byte ptr [esp], al`, later pushed as a dword with
`mov ecx, [esp]; push ecx`), where the draft has one `cmp eax, 0FFh; ja` and the byte in a register.
`CControllerConfigManager::GetControllerSettingTextKeyBoard` (52fe10), whose draft had `Int32 Key =
GetControllerKeyAssociatedWithAction(Action, ArrayToEnter);` and tested `Key >= 0 && Key <= 255`. VC10 folds it the
same way, where Steam's 53e440 doesn't.

**Try:** check the DWARF (`../gtasa-android/tools/locals.py`) for the local. 52fe10's has none: the original calls the
accessor (inlined) at each use, `if (GetControllerKeyAssociatedWithAction(Action, ArrayToEnter) >= 0 &&
GetControllerKeyAssociatedWithAction(Action, ArrayToEnter) <= 255)`, and so in the `AsciiText[0] =`, the `switch` and
the `- rsESC`. Its row for the test, 3955:70, has the `&&` where the call's 58 characters put it (r15c clang gives 71
for this form with tab indents and 77 for the member written out). With the calls cl 13 gives 1.0's bytes, and VC10
gives Steam's apart from the class's offset. The reads are CSE'd into one load either way: what the local changes is
that the two compares are on one variable, which both compilers merge.
