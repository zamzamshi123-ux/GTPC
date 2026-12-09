# 2026-12-04: (num4) the scripts' numbers named (#4452)

The script*.cpp files' counted literals were mostly the commands' argument counts (`CollectParameters(n)`,
`StoreParameters(n)`, 425 of them) and the text labels' lengths.

## Done

- `tools/bare-literals.py` leaves out `CollectParameters(n)` and `StoreParameters(n)` as it leaves out
  `ScriptParams[n]`: the count is the command's number of arguments, read straight off the subscripts after it.
- `ReadTextLabelFromScript(Label, N)` takes `sizeof(Label)` where Label is the local array of N it fills (the
  FX, anim, IPL, clothes and debug labels and the plates), in script4, 8, 9, 10, 11, 12 and 13. script4's FileName
  (50 bytes, read as 15) keeps its number.
- `script.h`: `SCRIPT_SEARCHLIGHT_ID_OFFSET` (the searchlights' cone ids, 534 + the entry), invented.
- Existing names: specialfx.h's `CHECKPOINT_*` types (AddScriptCheckpoint's colour switch) and `MODEL_SPECIAL01` (the special
  characters' models, 290 + the slot). TASK_DRIVE_POINT_ROUTE_ADVANCED's car model 1 keeps its 415 with a comment naming
  `MODEL_CHEETAH`: script11.cpp doesn't include ModelIds.h.

## Decided

- Comments in place of names: the plates' 8 characters and a terminator (CustomCarPlateMgr.h, which the scripts
  don't include, has `CARPLATE_NUM_CHARS`), the checkpoint's pulse and GetPadState's button numbers.
- The local `Char Label[10]` buffers and the program counter steps (`+= 3`, `+= 4`, the argument types' sizes) stay
  as they are: the buffer or the type beside them says what they are.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: the script files (script*.cpp and script.h) 953 → 905 counted literals by these edits, and
480 with the argument counts left out.
