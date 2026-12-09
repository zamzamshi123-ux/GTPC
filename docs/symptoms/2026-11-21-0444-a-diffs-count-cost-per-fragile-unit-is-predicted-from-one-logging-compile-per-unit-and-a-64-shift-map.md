# A diff's count cost per fragile unit is predicted from one logging compile per unit and a 64-shift map

Family: tools

**Symptom:** a header (or .cpp) change has to be checked against the count-fragile functions
([count-fragile functions](../decompiling.md#count-fragile-functions)) before it lands. run-tool won't run
`count-windows.py`, so windows get probed by hand one try-func at a time, and two PRs that each fit can overflow a window
together (Stats.cpp's 55a780 after #3640 and #3642,
[11-21-0120](2026-11-21-0120-two-data-placements-that-each-fit-a-count-window-can-overflow-it-together-so-measure-them-combined.md)).

**Try:** map every window in one run, then size each change against the map without compiling. crO (2026-11-21) made
both as scripts in `~/.cache/gtasa-pc/research/crO/bin/` (usage in its `README.txt`); they only drive run-tool's
try-func.py and logging-cl.py.

- **The map** (`cwprobe.py --repo WT --full --json OUT`): per top-of-file shift, one `try-func.py SOURCE --flags
  /FI<pad>` per fragile unit reads all of that unit's fragile functions at once; the pad goes ahead of the precompiled
  header (build.py makes a PCH per flag set, the pad included), and the first unit of a shift builds that PCH for the
  others. All 13 units at all 64 shifts took 7 minutes at 8 jobs (832 compiles), -16..+16 about half that. A `c` marks a
  function whose only problems are references "from another function" (its own bytes keep: 4e6f60 at shifts 28-42 is
  4e6c30's cascade, as crB found). Rooms on main 877732bf5 (`-a..+b` = symbols that can go ahead of every key):

  | unit | functions (room) | joint |
  |-|-|-|
  | Camera.cpp | 518500 -31..0, 51a740 -10..+2, 51b120 -15..+27, 51b850 -11..+10 | **-10..0** |
  | PedGroup.cpp | 5f8180 | **-5..0** |
  | Stats.cpp | 55a780 (keeps at 0, 3-8, 10, 11, 13, ... 62, 63; #3665 moved it from 0..+2) | **-2..0** |
  | ControllerConfig.cpp | 52fe10 | **0..+2** |
  | AEPoliceScannerAudioEntity.cpp | 4e6c30 -21..+27, 4e6f60 0..+11 | **0..+11** |
  | carctrl.cpp | 430050 | -4..+4 |
  | StencilShadows.cpp | 710d50 | -13..+11 |
  | Init_overlay.cpp | 5bd830 | -21..+27 |
  | AEPedSpeech, shopping, EventHandler, train, carai | 4e4840, 49b6a0, 4c2610, 6f8170, 41da30 | +15 or more each way |

- **The predictor** (`cwbase.py` once per main, then `cwpredict.py --diff A[..B]`): one logging compile per unit gives
  each fragile function's `refs=0` keys (crB's rule, 11-20-0038: the bytes follow only the release order, sorted by key
  mod 64 and newest id first), and one `/E` with the precompiled header's text as a plain `/FI` gives the order symbols
  are numbered in, the PCH's headers first. For each hunk the change costs its new lines' symbols less its old lines'
  (the count rule of 11-19-1947 and 11-20-0038), and each key moves by the hunks placed ahead of it in that unit's
  stream; a uniform move reads the map, keys moved apart are looked up among the release orders the 64 shifts give.
  Two costs the tables didn't have: **defining a static data member that the class declares (`bool
  CStats::usingSexCheat;`) costs 0**, and so does **defining a variable the file declared `extern` earlier** (`const
  float DRIVING_STD_STAT_SPEED = ...;` after its `extern`): the symbol is the declaration's. #3643 moved two such member
  definitions in Stats.cpp and no key moved for them; #3665 removed Stats.cpp's 18 externs and their definitions, and
  its keys moved by the externs alone.
- **Checked:**
  - 987704dfa (main before #3640) to 7177a5109 (25 commits later): every key delta of all 17 fragile functions as the
    logging compiles measured them (17 of 17), and the 64-shift maps of 7177a5109 predicted from 987704dfa's: 1078 shifts
    right, 0 wrong, 10 unknown (Camera's keys moved apart into orders 987704dfa's sweep never made).
  - 7177a5109 to 877732bf5 (#3665's Stats.cpp TweakFloats among six commits): every key delta again (17 of 17, Stats'
    lists -1 and its 48 literals -19). The two groups split, into a release order no shift gives, so the predictor says
    UNKNOWN for 55a780 there (try-func: it keeps), and the other 16 functions' maps were right at all 64 shifts.
  - the release-order model on all three maps: shifts with the same computed order always had the same verdict (17
    functions, 0 conflicts on each tree). Stats' 55a780 has 61 different orders in 64 shifts, so for it only a uniform
    move (every key the same delta) can be read off the map.
  - #3640 and #3642 on 987704dfa, whose Stats.cpp 55a780 kept at shifts 0, 2 and 3 but not 1, 4 or 5: #3640 alone is +3
    ahead of Stats' keys (gamelogic.h's three static members, 2 each, less `FindNearestLegalDirection`'s 3), KEEP;
    #3642 alone is +2 (cheat.h's static `m_nLastScriptBypasstime`), KEEP; both are +5, **DIFFERS**; with datB's
    payment `GenerateCheatHashKeys()` +6, KEEP: what each tree's build found (the merge's build differs by 3 bytes at
    55b00f, in 55a780). The logging compiles of the four trees measured the same deltas for all 17 functions. A static
    data member is 2, not 1.
  - pay8's #3676 on 35ede40f5 (StatsDisplayList.h's include, `bHideStatUpdateMessages` at the top, FileLoader.h's
    two DWARF declarations): cwpredict said ALL KEEP, with Stats at +6, and cwprobe on the branch measured the same
    (Stats `..######.##` over -5..+5; Init_overlay and shopping keep). The merged build matched.
  - try-func on a tree whose build didn't match compares against that build: on the merge of #3640 and #3642 every
    fragile function "matches" at shift 0. cwprobe.py refuses such a worktree.

Use it before landing a header change: `cwpredict.py --repo WT --diff <WT's base on main>` prints, per function, KEEP or
DIFFERS with the keys that move and the room left round the new place; UNKNOWN (an order no shift made) still needs
try-func. A change that lands on main moves the map's place: re-run cwbase.py and cwprobe.py on the new main (about 12
minutes together), and predict a PR against the main it will merge with, other open PRs merged in.

An UNKNOWN can go either way. For #3622's three Camera.cpp definitions at Android's place, cwpredict gave UNKNOWN for
51a740, and measured it DIFFERS (cam, #3691): 51a740 keeps only with -8..-14 symbols taken out between
`gHandShaker` and "BUSTED", or -6..-14 between "BUSTED" and `gHCM`, and nothing backed goes there, so the tag stays.
Template static data members aren't modelled ("template not modelled"); datI's nine in TaskSeekEntity.h (#3694)
measured 0 in every fragile unit with `cwprobe.py --full`.

**cwpredict's symbol counter can be far off, both ways (blk, #3792).** It counts each hunk's symbols by the declaration
tables, and two kinds of declaration aren't priced right:

- **a class nothing in the unit instantiates, with in-class bodies, is overpriced.** Moving CTaskSimpleHitFromBehind
  and CTaskSimpleHitWall into TaskAnims.h at Android's places (:377/:600, #1157's note) was predicted at +44 with
  51a740 and 51b120 DIFFERS. try-func and cwprobe measured +4, and every fragile function kept (Camera -6..+6 to
  -10..+2, EventHandler -20..+32 to -26..+28, TaskPolice +21 to +17). #3790 then landed the same move;
- **an enumerator added to a class-scope enum is underpriced.** BULLETPROOF_CHEAT=61 and SUPERPUNCH_CHEAT=67 in
  CCheat's eCheat (Android cheat.h:204/210, replacing Events.cpp's file-local enum) were counted 0, and UNKNOWN for
  Stats' 55a780. They're +2 in every cheat.h reader: Stats -1..+0 to 0..0 (on its old +2 keep point), carctrl -2..+32
  to -4..+32, Init_overlay -31..+3 to -31..+1.

And it models an extern's or prototype's removal as -1 at its line, where a function's prototype is 1 plus its
parameters (ext, #3802, in
[11-22-0402](2026-11-22-0402-an-extern-that-only-gives-a-global-its-symbol-number-early-is-an-unbacked-count-key-so-check-cwbases-decl-site-and-removing-it-is-a-fix.md)).
So read DIFFERS as "measure it": before calling a backed change count-blocked, run try-func on the fragile units, then
cwprobe `--full` on the branch.

**A function with keys on both sides of an edit has its own keep set (blk2, #3822).** Stats.cpp's ConstructStatLine
(55a780) has keys ahead of cheat.h (StatsDisplayList.h's) and keys after it (its literals). cheat.h's
BULLETPROOF_CHEAT/SUPERPUNCH_CHEAT (+2) moves only the later group, so the two groups split, and cwpredict says UNKNOWN, as the
top-of-file map can't be read for a move that isn't uniform. Measured by try-func on main 7d6acca58: +2 breaks it
(1 failed), and +3 and +5 keep it, with StatsDisplayList's keys where they were. That agreed with the top-of-file map
this time, but only the measurement says so. blk2 paid the +2 with three of cheat.h's DWARF-only declarations, ShowChaseStatCheat,
FixCarCheat and DoDebugCheats (libGTASA's cheat.h:240, 258 and 325), for +5 (cheat.h:123-129, 146-147, 179-180),
where Stats keeps (room -2..+0). For an edit between a function's key groups, read cwpredict's UNKNOWN as "try it":
the keep set is the function's own and can have holes.

**An UNKNOWN is not a DIFFERS (dod2, #3862).** dod2's combination split two functions' key groups into orders no sweep
had made. ControllerConfig's 52fe10 had its literals at +4 and TheText at +3, and Camera's 518500 had TheText at +4 and
a literal at +2. cwpredict said UNKNOWN for both, and a whole-file try-func of each unit kept them. So try-func an
UNKNOWN before giving a lead up as count-blocked. It is one compile per unit. dod2 left about 40 Stats-late declarations
unmeasured: they move only 55a780's 48 literals, and cwpredict calls that order UNKNOWN. They are leads for try-func on
Stats.cpp (`~/.cache/gtasa-pc/enum/dod2-result.txt`).

**Measure a split with cost-0 hooks, one compile per point (dod3, #3883).** An UNKNOWN is a key-shift vector no sweep
made, and editing real declarations to reach each one is slow. dod3's `meas.py` (`~/.cache/gtasa-pc/enum/dod3/bin/`)
appends 63 hooks to the end of one header per group of keys that move together, and removes them afterwards:

```cpp
#if DOD3H0 >= 1
extern int zzDod3H01;
#endif
// ... up to 63
```

An unset macro is 0 in `#if`, so the hooks cost nothing until `try-func.py <unit> --flags "/DDOD3H0=7 /DDOD3H1=33"`
sets how many symbols each header adds, which gives any split in one compile. It runs the points in parallel and keeps
the verdicts in `meas.json`. A header's end moves exactly the keys after it, so that is a group boundary, and the
groups have to nest (meas.py checks it). It measured:

- **Stats' 55a780 with only its 48 literals moving** (its 8 list keys fixed), at L = 1..63. That is what a Stats-late
  header gives, and cwpredict calls it UNKNOWN. It agrees with the uniform top-of-file map at every L except 22-24,
  26-29 and 33: it keeps at 22 and 29, where the uniform map breaks, and breaks at 23, 24, 26-28 and 33, where the uniform
  map keeps (meas.json against `probe-full-base.txt` on 078818b57). dod3's summary, "the uniform map except at 22..28",
  leaves out 29 and 33.
- **ControllerConfig's 52fe10 with its 37 keys moving and the odd one at 0 or +2**: the uniform map except at L 59 and
  60.
- **carctrl's 430050** at ten (k1, k2) points from (40, 7) to (48, 14), and **Camera's 518500** at 21 (k1, k2, k3)
  points with k1 61..64, k2 52..62 and k3 4: all keep.

`gsearch3.py` then searched dod2's groups with these tables standing in for cwpredict's UNKNOWNs, and found the
78-item combination with every fragile function KEEP. try-func and cwprobe on the real tree agreed. The landed points
were Stats' literals +51, ControllerConfig +24 with the odd key at 0, carctrl (45, 11) and 518500 (64, 59, 4). Don't run
meas.py beside other try-func runs on the same worktree: it edits the headers in place while it runs.
