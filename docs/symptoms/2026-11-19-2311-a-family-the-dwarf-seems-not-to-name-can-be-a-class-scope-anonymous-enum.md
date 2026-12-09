# A family the DWARF seems not to name can be a class-scope anonymous enum

Family: data

**Symptom:** a member is a plain integer in libGTASA's DWARF, the values it's compared with have no file-scope enum,
and a header comment says "the DWARF has no enum", so the names in our text are invented or Android's. setpieces.h
had Android's invented `SETPIECE_*` defines for `CSetPiece::Type` (a `UInt8`) on that reading.

**Try:** look the names up with their parent before giving up: `llvm-dwarfdump --name=<enumerator> -p` shows the
enclosing DIE, and the enum can sit inside the class, anonymous (inv, #3448). `CSetPiece`'s is at setpieces.h:34, the
class at :30, values 0-8, and replaced the defines in place (+10 symbols):

```cpp
    // Type's values: the DWARF's anonymous enum inside the class (setpieces.h:34). The script's ADD_SET_PIECE passes them
    // as numbers. Were Android's invented SETPIECE_* names
    enum
    {
        SP_NONE,
        SP_TWOCOPCARSINALLEY,  // two cop cars drive slowly at a player on foot
```

The same inventory found `CCover`'s `NUM_COVERPOINTS` (cover.h:60 inside CCover at :56, const_value 100), which named
`m_aPoints[100]` and cover.cpp's six literal 100s (#3456), and the class-scope enums of CActiveSkidmark (skidmarks.h:60,
EMPTY/ACTIVE/INACTIVE, landed by #3507), CVehicleModelInfo's lights (VehicleModelInfo.h:274) and
CEventPlayerCommandToGroup's GROUP_COMMAND_* (Events.h:3275). In a count-fragile unit such an enum costs its symbols
where the class declares it, not like a pad of the same size at the header's front: on Camera's unit with #3449 the
lights' +5 moved 51b850 where a front pad of 5 didn't (inv2), so only a trial at the real place decides. An enum the
DWARF puts inside a function is [11-19-1233](2026-11-19-1233-a-files-enum-or-static-table-moved-into-the-function-the-dwarf-puts-it-in-keeps-cl-13s-bytes.md).
