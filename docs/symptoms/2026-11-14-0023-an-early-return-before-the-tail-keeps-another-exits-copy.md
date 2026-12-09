# An early return ahead of the function's tail decides which failure exit cl keeps whole

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** a function with several `CloseFile(); return false;` exits ends in `if (bOk) { ...; return true; } return
false;`. Everything is the original's except one exit far up the function (a loop's `if (ms_bFailed)`): the original
keeps it whole, with its own epilogue, while cl turns it into a `jmp` into another exit's copy (`merge tail` in the
blocks log) and the code after it moves. Turning the far-off exits round, `break`s, `else`s and the other tests' sense
don't change it. `CGenericGameStorage::GenericSave` (5d13e0), 200 bytes.

**Try:** the last test as an early return, `if (!bOk) return false; ...; return true;`. It matched 5d13e0 outright: the
form of the final `return false` changes which copies the cross-jumper meets first, all the way up the function. Android's
line table showed the form (`../gtasa-android/tools/lines.py libGTASA.so <mangled> --cols`): the test is at line 392 and
the tail's first call at 395, column 2, one indent, so outside the test. A row's column gives its depth (one tab per
level, so column d+1 for a statement at depth d, d+5 for an `if` condition), which settles whether a statement is inside
an `if` even when the arms have no rows of their own.
