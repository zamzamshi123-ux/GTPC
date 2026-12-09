# Parallel try-func runs poison the compile cache, and source lines move no window

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a `/FI` shift map changes after a header edit that `il-dump.py` shows moving no symbol, such as comment lines
or a constant in an inline's body that the function doesn't use (2026-11-15-0106, now retracted). Repeating the map
serially gives the same wrong answer.

**What it is:** `try-func.py --flags` compiles into the same file as every other run of that source in the worktree,
`build/src/<stem>.obj` (`build.compile_source`), and its /Od copy into `build/src-od/<stem>.obj`. When two runs of one
source go at once with different flags, one can read the other's object. It also copies that object into the shared
compile cache under its own key (`$GTASA_OBJ_CACHE/compiled`, shared by every worktree), so the wrong object stays.
Any later run with the same flags and inputs, serial or not, gets it back from the cache. The key is the toolchain,
the flags as text, the stem and the source's include tree. A `/FI` file's contents aren't in it, only its path, so
writing different contents to the same `/FI` path also brings back an old object. `frame_table` (`--frame`) always
writes `build/src/frame.asm`, and `il-dump.py` empties `build/il-cl/work` on every run, so neither can run twice at once
in one worktree either.

solo95's `win.py` ran the seven fragile functions with four `try-func` processes at once, so Camera.cpp's three
functions compiled Camera.cpp with different `/FI` files at the same time. Compiling those keys again fresh (cl run on its
own, into a private folder) against what the shared cache holds under them, for all 64 shifts:

| tree | Camera.cpp keys whose cached object isn't what that shift compiles to | the cached object is |
|---|---|---|
| 97f43e295 (old body) | shift 12 (518500 matches in it), 24 (51a740 fails in it) | at 12 the code of shifts 13-16, at 24 that of 25-27 |
| 829aaaaee (`& 0xF` and two comment lines) | 1 (51a740 fails), 14 (518500 fails), 28 (518500 matches) | at 1 and 14 the code of shifts 3-12, at 28 that of 29-37 |
| f0ce13963 (`& 0xF`, no comment) | none | |

Those are the edges solo95 put down to the comment lines and the `& 0xF`: 518500's at 12, 51a740's at 24, and 51a740's
failure at shift 1. Fresh, the 64-shift maps of all three Camera functions are the same on all three trees. Neither the
two comment lines nor the `& 0xF` moves anything.

**Lines don't matter:** the build passes no `/Zi`, `/Z7` or `/Zd` (`CL_FLAGS` + `/J`). C2 still gets source lines in
the IL, as the logging compiler's `commute` and `blocks` lines show, but nothing that decides these windows uses them.
On 131352ba7, each compiled alone into its own folder with no cache and compared with that file's code at
shift 0, at every shift from 0 to 64 (`/FI` of 0 to 63 declarations), the maps were the same:
- Vehicle.h, 0, 2 and 7 comment lines above `GetBodyDirtLevelUInt8` (ahead of all of Camera.cpp's pins): 518500,
  51a740, 51b120.
- Camera.cpp line 1, 0, 5 and 30 blank lines (ahead of everything); 30 blank lines inside `Process_DW_HeliChaseCam`
  (after every pin).
- 30 blank lines at line 1 of Init_overlay.cpp (5bd830), ControllerConfig.cpp (52fe10), shopping.cpp (49b6a0) and
  PedGroup.cpp (5f8180).

**Try:** sweep serially, one process at a time per worktree, and give each `/FI` file contents of its own path. For a
map that has to be trusted, compile with `vc7.run` into a private folder and compare the function's section (its bytes,
with relocations by name and `$L` labels by offset) with the shift-0 object, which skips the cache. If an older map
disagrees with a fresh one, suspect the cache before the source. Line numbers can be left out of a count-fragile
function's explanation: put a header's comments where they read best.

**Fixed (tl2, 2026-11-15):** try-func.py and il-dump.py now compile into a folder of their own run under `build/tmp`, and
only build.py's own link writes `build/src`. The cache key covers the contents of a `/FI` file and what it and an extra
`/I` folder reach, and `tools/verify-cache.py` compares the cache's entries for the tree with fresh compiles. Parallel
sweeps in one worktree are safe; serial running and a path per contents are no longer needed.

**Still true for sweeps that rewrite the source** (evh5, 2026-11-28; tools/build.py on cd9f04a8d). tl2's fix keeps one
run's objects from another's. It can't help when the sweep itself changes the file. build.py's `compile_key` digests
the source's include tree (`inputs_digest`) when it makes the key, and cl reads the files again when it compiles. A
sweep that writes each variant into the one source and then runs try-func, as evh5's `pgsweep.py` does for
PedGroup.cpp, can't run several at once:

- a run can compile another variant's text;
- if that happens between the key and the compile, the cache keeps one text's object under another's key.

evh5's first 64-shift PedGroup sweep (`g/t2/pg2`) ran 8 try-func at once on PedGroup.cpp. No wrong result was seen,
and its keys belong to an intermediate PedGroup.cpp text no branch has. Every later sweep ran serially, and #4314's
numbers come from clean builds, which aud124 reproduced exactly. The fleet's rule since then is to run try-func, and
any two builds, one at a time.

**Try:** run in-place sweeps serially. For parallel ones, write each variant to a file of its own, as uil2's
`trypar.py` does with sibling files in the unit's folder
([its entry](../journal/2026-11-28-0542-uil2-per-unit-il-gaps-ahead-of-the-precompiled-copies-and-clothesbuilders-octtree-h.md)).
If an in-place sweep did run in parallel, `tools/verify-cache.py --source <file>` compares the cache's objects for the
tree's keys with fresh compiles.
