# 2026-11-10: try-func.py only adds alias rows, and picks their labels like the other files

**Done:** five ways `try-func.py` wrote `config/aliases/` wrong in the last two days, each reproduced on main and fixed:

- `?Min@CMaths@@SAMMM@Z,max` (#1195, #36): the map shows `_max` (404330) as `max`, and the tool put the underscore back
  only for names that aren't an asm label, but `max` is one too, the float `?fBikeBurstForceMult@@3MA` at `8d322c`. The
  call linked there. Labels now go by the asm file the address is in.
- `??2@YAPAXI@Z,_Znwj` rewritten to `_Znaj` by `--equivalent` on `CPool<ColDef>`'s constructor (ColStore.cpp, 410f80):
  the record overwrote any row for a name its function refers to. Rows are now never changed: a reference that goes
  somewhere else than the file's row is `REFUSED`, with what to look at (`#include <new>` for `??2` and `??3`).
- Five ModelInfo.csv rows "dropped" in #1318 and #1320 weren't: the file had rows appended out of order by merges, the
  record sorted the whole file, and the diff showed them moving as removed and added. Rows are now inserted where they
  sort and the rest are left where they are, so a record's diff only adds; each added row is printed.
- `?GetWantedLevel@CPlayerPed@@QAEHXZ,_ZN10CPlayerPed14GetWantedLevelEv` (#1422): 41be60 has two labels and the map
  lists that one first. A new row now takes the label the other files' rows give the name if it's at the same address
  (read through the map's assignments too), then one with the name in it, then the first.
- `+b: _$E25 went to ZN8CIdleCamD2Ev` for gIdleCam's initialiser (84d720, #1404): an `atexit` function's key now has the
  global's name and its class as what its label may have in it, and a reference to a function recorded under the same
  name or key passes whatever its label says. 84d720 passes on main now, and can be accepted.
- `--draft` writes the rows of the draft's `??_C@` and `__real@` constants, from the one address its asm reads that holds
  the same bytes, unless another file has a row for one already. Re-recording the drafts of AnimManager, pickups,
  AEVehicleAudioEntity and carctrl with their rows stripped gave every row back as it was, and found ones that had none.

**Learned:** carctrl.cpp's drafts read `??_C@_0CI@OCCGDKOL@tell?5Obbe?5it?5happened?5again?5?$CFd?1?$CF@` and
`__real@bfe0000000000000` with no row anywhere, so they read 0 in the non-matching build; AnimManager.cpp's draft
`LoadAnimFile` uses 8.0 and 32.0, which no instruction of its asm reads directly. VehicleModelInfo.csv has
`??2@YAPAXI@Z,_Znaj` where 42 files have `_Znwj`, which makes the name contested. None of these was changed here.

**Next:** re-record carctrl.cpp's drafts with `--draft` to add the two rows, and look at VehicleModelInfo.cpp's `new`.
