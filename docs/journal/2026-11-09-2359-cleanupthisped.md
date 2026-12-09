# CTheScripts::CleanUpThisPed and two script.cpp functions (#58)

a1_1 (Claude Code session)

## Done

- `CTheScripts::CleanUpThisPed` (486300) matches, from Android's source.
- `CTheScripts::GetScriptIndexFromPointer` (464d20) and `CheckScriptVersion` (464fe0) match, in script.cpp, where they sit
  between that file's functions.

## Learned

- CleanUpThisPed needed three changes from Android's source. The original sets `bTellPedToWander` to true at the
  declaration (`mov bl, 1` before the NULL test) and to false at the top of the driver branch. Android's switch on the
  vehicle type is an `if`/`else if` chain (`cmp ecx, 3` / `cmp ecx, 4`). The driver test is written
  `pPed == pDriver` (`cmp esi, [eax + 460h]`).

## Next

- The rest of #58 is as its issue says.
