# 2026-11-16: try-func.py --draft on a recorded draft writes nothing (tl3)

**Done.** asm12 and asm11 found `try-func.py SOURCE ADDRESS --symbol S --draft` (and with `--diff`) writing config/
for a draft that was already recorded. Reproduced on 4b034e136:
- osw.cpp 745920 `--draft`: four string rows added to config/aliases/Game/win/osw.csv.
- roadblocks.cpp 4619c0 `--draft --diff`: `__real@3f70a3d7,unk_859cd4` added to config/aliases/Game/Control/roadblocks.csv.
- TaskCarUtils.cpp 6513a0 `--draft --diff`: its row's fill went from 00 to 90.

The cause: `--draft` called `record()` for every run, whether or not the row was there. `record()` replaces the row,
working the fill out again from what the draft compiles to now (`fill_after`), and adds alias rows for the draft's
constants (`draft_constants`). `--diff` had nothing to do with it. A plain comparison never wrote anything.

The fix, in tools/try-func.py: `--draft` on a function config/matched/ already has as that draft (same address,
source, symbol, status nonmatching) only compares it and says how to record it anew (take its row out). A new draft,
or one going from another status, is recorded as before, with the aliases for its constants. config/matched/ files are
now written only for sources that had something recorded, not for every source a recording option was given for.
Also, `asm_path` crashed on the missing asm/rwcseg folder (git drops it now that all of it matches) when given a
function whose asm was already gone; an absent folder now counts as empty.

Checked on a scratch copy of roadblocks.cpp (removed afterwards): `--accept` of 460ee0 wrote its matched row and four
alias rows; `--draft` of 4619c0 wrote its row, its labels and `__real@3f70a3d7,unk_859cd4`; a second `--draft --diff`
of it wrote nothing. The three commands above leave config/ unchanged.

**Learned.** The non-matching link doesn't need a draft's constant rows: `ready_object` localises an unaliased constant,
so the link resolves it to the object's own copy in a discarded section. The exe then reads the wrong value there, as
`draft_constants` says; that's a run-time problem, and the non-matching build only has to link. `build.py --nonmatching --link-only` prints `built` without the roadblocks row, so it
wasn't added.
