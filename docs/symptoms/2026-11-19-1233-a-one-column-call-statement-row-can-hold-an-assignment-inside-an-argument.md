# A one-column call statement row can hold an assignment inside an argument

Family: tools

**Symptom:** cl 13 stores a value to a local's slot that nothing reads (a dead store the original has too), so our
text assigns the local on a line of its own, but libGTASA has no row for that line: the read is part of the call's
statement. `CRunningScript::ProcessCommands2100To2199` (470a90), `COMMAND_ENABLE_ENTRY_EXIT_PLAYER_GROUP_WARPING`:
row 4662 is the `FindNearestEntryExit` statement alone, and without `fRadius` the code differs from +aa8 (ld3).

**Try:** the assignment inside the argument (#3424). It fits the one statement and keeps cl's dead store to the
slot:

```cpp
EntryExitID = CEntryExitManager::FindNearestEntryExit(
    CVector2D(*(float *)&ScriptParams[0], *(float *)&ScriptParams[1]),
    fRadius = *(float *)&ScriptParams[2], -1);
```

Don't read `[no location]` on such a local as "never assigned": r15c drops a float local's location when it's only
passed to a call (softfp), with the assignment inside the argument or on its own line.
