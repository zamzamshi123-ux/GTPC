# 2026-11-30: (mscr) magic numbers: the script machine's core (#4500, part of #4452)

## Done

- `Control/script.h` gains named `#define`s for:
  - every CTheScripts, CRunningScript and helper array's length (`NUM_SCRIPTS`, `NUM_LOCAL_VARIABLES`,
    `NUM_MISSION_CLEANUP_ENTITIES`, `NUM_USED_OBJECTS`, ... `NUM_SWITCH_JUMP_TABLE_ENTRIES`, `NUM_SCRIPT_PARAMS`);
  - ScriptSpace's layout: `SIZE_MAIN_SCRIPT` (200000) and `SIZE_MISSION_SCRIPT` (69000), `SIZE_SCRIPT_SPACE` their sum;
  - the two timer locals `SCRIPT_TIMERA` / `SCRIPT_TIMERB` (32, 33) and the text labels' lengths (8, 16);
  - a script thing handle's layout (`SCRIPT_THING_INDEX_MASK`, `_REFERENCE_SHIFT`, `_MAX_REFERENCE`);
  - the "find the ground" z (`SCRIPT_FIND_GROUND_Z`, -100), AND_OR's state ranges, the upside-down car check's
    tuning, a free stuck-car slot's position and the intro text lines' defaults.
- `Control/commands.h`: a command word's layout (`COMMAND_NOT_FLAG`, `COMMAND_ID_MASK`,
  `NUM_COMMANDS_PER_PROCESS_FUNCTION`), an array argument's global-index bit, and `COMMAND_DO_DEBUG_STUFF` (2638, the
  one opcode case still written as a number).
- `script.cpp` uses them.

## Learned

- Android's text and libGTASA's DWARF name none of these: the script CUs' DWARF has only the enums PC's script.h
  already carries (CLEANUP_*, ARGLIST_*, SEARCHLIGHT_*, ...). Every new name is ours, marked `// real name unknown`.
- Every opcode case was already a `COMMAND_*` enumerator except 2638.
