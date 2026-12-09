# 2026-11-30: (mscr) magic numbers: script2.cpp to script7.cpp (#4500, part of #4452)

## Done

- `Control/script.h` gains the commands' common arguments: `SCRIPT_SPEED_SCALE` (50: script speeds are per second,
  the game's per 50th of a second), `SCRIPT_NODE_SEARCH_ANY_DISTANCE` (999999.9), `SCRIPT_STAND_STILL_FOREVER`
  (999999) and `SCRIPT_MAX_ENTITIES_FOUND` (16, the CWorld::Find* buffers).
- script2-script7 (and script.cpp's three text label reads) use them and #4503's names: every
  `ReadTextLabelFromScript(..., 8 / 16)`, the find-the-ground z, the script thing handle's layout in
  GetNewUniqueScriptThingIndex / GetActualScriptThingIndex, ScriptSpace's mission part in
  LOAD_AND_LAUNCH_MISSION_INTERNAL, AND_OR's ranges in UpdateCompareFlag, and the array bounds.
- script5.cpp's two `case 3:` entity type switches are `case ENTITY_TYPE_PED:`.
- script7.cpp's named const locals (fmb's symbol payment) keep their symbols; only their initialisers are now the
  defines.

## Learned

- Every `-100.0f` in these files is the find-the-ground sentinel: the `<=` tests and the z handed to
  HighlightImportantArea / HighlightImportantAngledArea, which test it the same way. script9's pickup "no position"
  (-100 too) is another meaning and is left for its own PR.
