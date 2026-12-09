# 2026-11-15: do source lines move the count-fragile windows? (solo100)

**Question:** solo95 (#2556, docs/symptoms/2026-11-15-0106-*) found that two comment lines in Vehicle.h, with the
getter's `& 0xF`, made 51a740 fail at shift 1, with no symbol moved. Was something other than symbol numbers deciding
the windows, such as line numbers?

**Answer: no.** Neither lines nor the `& 0xF` move anything. The edges came from cache entries left by parallel `try-func`
runs (docs/symptoms/2026-11-15-0251-*). Compiled fresh, each on its own into a private folder with no cache, the 64-shift
maps of solo95's three trees (97f43e295, 829aaaaee with the comments, f0ce13963 without them) are the same for 518500,
51a740 and 51b120. The shared cache holds wrong objects for 97f43e295 at shifts 12 and 24, and for 829aaaaee at 1, 14
and 28. Those are the edges solo95 reported. The build passes no `/Zi`, `/Z7` or `/Zd`. C2 has line numbers from the IL
(the logging compiler's `commute` and `blocks` lines), but none of these windows depend on them.

**Line probes on 131352ba7**, all serial: blank or comment lines ahead of every pin (Vehicle.h above the getter: 0, 2, 7;
line 1 of Camera.cpp: 0, 5, 30; line 1 of Init_overlay.cpp, ControllerConfig.cpp, shopping.cpp and PedGroup.cpp: 0, 30)
and after them (30 inside `Process_DW_HeliChaseCam`). No map changed. The maps, as shifts that match (shift N + 1 =
`/FI` of N declarations, 0 = none, compared with the shift-0 object):

| function | matches at shifts |
|---|---|
| 518500 | 0, 2, 13-19, 21, 29-64 |
| 51a740 | 0-2, 17-24, 47-49, 54-64 |
| 51b120 | 0-16, 38-64 |
| 5bd830 | 0, 16-62, 64 |
| 52fe10 | 0-7, 10, 12, 14, 16, 18, 20, 22, 24-36, 41-42, 47-49, 53-64 |
| 49b6a0 | 0-61, 64 |
| 5f8180 | 0, 64 |

**try-func in parallel:** it shares output paths. `--flags` compiles into `build/src/<stem>.obj`, the same file as the build
and every other run of that source in the worktree (the /Od copy goes to `build/src-od/<stem>.obj`, and `--frame` to
`build/src/frame.asm`). Two runs at once can read each other's object, and the run then copies the object it read into
the shared `$GTASA_OBJ_CACHE/compiled` under its own key. That key covers the flags as text but not a `/FI` file's
contents. After that, serial runs get the wrong object back too. solo95's `win.py` ran four `try-func`s at once, so
Camera.cpp's three functions raced each other. `il-dump.py` also empties one `build/il-cl/work` per worktree on every
run.

**Steps 3 and 4** (recovering the original's line layout; what else the comments did) aren't needed: nothing is
line-based, and the `& 0xF` alone moves no window either.

**Decided:** docs only. The 0106 symptom is marked retracted, and decompiling.md's count-fragile section says to sweep
one run at a time. No code changed, no pads. The comment that #2556 moved to Vehicle.cpp could go back to Vehicle.h,
but that's left to whoever next edits the getter. For tools (not changed here): per-run output folders for
`--flags` compiles, and the `/FI` file's contents in the cache key, would make parallel sweeps safe. The poisoned
entries can't be reached any more (their `/FI` files are gone), so they do no harm.
