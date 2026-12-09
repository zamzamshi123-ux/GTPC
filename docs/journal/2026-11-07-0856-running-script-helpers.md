# CRunningScript's helpers from source

#57, part. `script.h` now has `CRunningScript`, `CTheScripts` and the classes they hold in full, so the `ProcessCommands`
functions can be taken one chunk at a time. 24 functions match, and three are drafts.

- This binary's `CRunningScript` is 0xe0 bytes with 34 locals, where Android has 42, and `ScriptSpace` is 269000 bytes, 200000
  for the main script and 69000 for a mission. The sizes in `CTheScripts` come from the distance between its labels in `.bss`.
- `ReadInt32FromScript` and its siblings read through a cast here, which matched at once. Android's `memcpy` copies weren't
  tried.
- `processCommandFuncs` is a file static, where Android has a function static, which wasn't tried, and PC has no bound check
  on it. It's `_opcodeHandlerTable` in the asm, and each of its 27 entries was followed to the right function.
- `GetIndexOfGlobalVariable` and the `StartNewScript` with an index were rewritten after compiling: drafts, each with a note
  on what the protection did.
- `SetCharCoordinates` is a draft for one thing: the original reads the vehicle's type, doesn't use it, and has no compare.
  Android's switch keeps two compares, an `if` or two cases keep one, and a lone `default:` loses the read. Its registers and
  everything else match.
- `CRunningScript__GetBaseIP` (`004859c0`) returns `BaseAddressOfThisScript`, and stays in asm, as Android has no such function
  and no name for it.

Next: the `ProcessCommands` functions from the smallest, and `script.cpp`'s car checks and `CMissionCleanup`, which only needed
these declarations.
