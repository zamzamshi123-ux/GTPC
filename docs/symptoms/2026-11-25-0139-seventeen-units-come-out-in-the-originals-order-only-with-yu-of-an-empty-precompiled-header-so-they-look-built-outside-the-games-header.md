# Seventeen units come out in the original's order only with `/Yu` of an empty precompiled header, so they look built outside the game's header

Family: tools

**Symptom:** a unit's functions are held to the end pass, and no definition order, include order or pad frees them.
Matrix.cpp has 12 of its 42 out of place: SetUnity, the SetRotate* and Rotate* functions wait for Maths.h's `Sin` and
`Cos`, which come in through the precompiled header (matrix.h, src/Game/precompiled.h:16). The original emits them in
its first pass. ordr (#4113, #3750) took this as a sign that the original's Matrix.cpp was compiled without the game's
precompiled header.

**Measured** (pchm, #3750 comment 7148791932, on main dd502c04c, research only): each game unit was compiled by hand
outside build.py, once with no `/Yu` and once with `/Yu` of an empty header. The objects were swapped into build/src
one set at a time, `link7.py --compare` was run, and main's objects were put back. 17 units then come out in the
original's order or close to it, with the same bytes:

| set | units (out of place, main to new) | setting that works |
|---|---|---|
| A | Matrix.cpp 12 to 2, AnimBlendAssociation.cpp 4 to 0, AnimBlendHierarchy.cpp 4 to 0, AnimBlendAssocGroup.cpp 3 to 0, AnimBlendSequence.cpp 1 to 0, RpAnimBlendClump.cpp 1 to 0, AETwinLoopSoundManager.cpp 2 to 0, AEWaterCannonAudioEntity.cpp 1 to 0, CarFXRenderer.cpp 2 to 0, CustomBuildingPipeline.cpp 2 to 0, handy.cpp 1 to 0 | no `/Yu`, or `/Yu` of an empty header |
| B | Quaternion.cpp 1 to 0, PC_PlantsMgr_overlay.cpp 2 to 0, VehicleAnimGroupData.cpp 1 to 0, font.cpp 1 to 0, credits.cpp 1 to 0, TxdLoad.cpp 1 to 0 | `/Yu` of an empty header |
| C (rejected) | tag.cpp 1 to 0, Timer.cpp 1 to 0, loadingscreen.cpp 2 to 0 | neither: `.bss` 236 of 240 groups either way |

- **Totals:** main has 206 of 11810 out of place in 83 objects (`.rdata` 298 of 331 groups, `.data` 215 of 216,
  `.bss` 239 of 240, COMDATs from the wrong object 0 of 16173). Set A gives 175 in 73, data unchanged. A and B give
  168 in 67, `.rdata` 299 of 331 (PC_PlantsMgr_overlay.cpp's strings now in the original's layout), the rest
  unchanged. None of the 17 units was touched by #4113 or #4115, so on today's main (198) the same swap should give
  160, but that hasn't been measured.
- **Bytes:** in every A and B object, each of the unit's own functions has the same bytes and relocations as main's
  object, apart from `$L` label numbers. `GTASA_PCH=0 try-func.py <unit>` on set A and `GTASA_PCH_FILE=<empty header>
  try-func.py <unit>` on A and B each end "0 failed". No full build.py was run with a per-unit switch, as that needs a
  change to tools/.
- **The `.bss` needs `/Yu`.** No `/Yu` changes the `.bss` layout from main's object in 268 of the 362 units that
  compile either way (pch4 counted 267 out of the original's place,
  [journal 2026-11-24-0239](../journal/2026-11-24-0239-pch4-the-game-was-compiled-with-yu-game-wide.md)), and an empty
  `/Yu` in 22. In set A each unit has at most two `.bss` symbols, so the two settings can't be told apart there. In
  set B, no `/Yu` puts font.cpp's, credits.cpp's and TxdLoad.cpp's `.bss` out of order (credits.cpp's
  `bCreditsGoing` and `CreditsStartTime` swap), and an empty `/Yu` keeps them right. Set C's units need their own
  headers precompiled for their `.bss` (tag.h, Timer.h and loadingscreen.h are in the game's list for that reason,
  [11-20-0421](2026-11-20-0421-a-real-precompiled-header-frees-header-touched-bss-but-no-header-list-lands-as-the-tree-is.md)),
  so they stay as they are.
- **Only a header with none of the game's headers frees them.** With a precompiled header of rwcore.h and rpworld.h
  only, Matrix.cpp goes to 10 and player.cpp from 0 to 4. With precompiled.h less matrix.h, Matrix.cpp goes to 8 and
  the AnimBlend*.cpp files don't change, because Maths.h still comes in through the other headers.
- **A global switch is out.** Without the game's header, 59 units come out worse: Camera.cpp 20 to 34, Events.cpp 6
  to 19, Vehicle.cpp 0 to 14, AEVehicleAudioEntity.cpp 0 to 26. And the units ord3 named as waiting on precompiled
  inlines (player.cpp 0, Collision.cpp 6, Weapon.cpp 3, pickups.cpp 1, TaskAttack.cpp 6, carctrl.cpp 3) don't change
  under either setting: what they wait for now isn't a precompiled inline.
- **Matrix.cpp's last 2.** Android's definition order gives the same 2. `CMatrix::SetUnity` (Matrix.cpp:114) waits
  because it inlines `ResetOrientation`, defined below it (122). Writing its nine stores out in SetUnity gives the
  same bytes and leaves 1 (scratch only). `SetRotate(const CQuaternion &)` (612) is held in the original, after
  `operator=` (604), and comes out in ours in the first pass. That one is open.

The compile lines (cl 13, run in the output folder with `vc7.env()`'s INCLUDE and LIB; `W` is the worktree):

```
no /Yu:    CL.EXE /nologo /c /O2 /Gy /GX /MT /J /IW\src /IW\deps\rw36\RW36\Graphics\rwsdk\include\d3d9 /Fo<stem>.obj
W\src\<unit>
empty pch: (empty.h = one comment line; pchunit.cpp = '#include "<abs>\empty.h"' + '#pragma hdrstop')
           CL.EXE /nologo /c /O2 /Gy /GX /MT /J /IW\src /IW\deps\...\d3d9 /Yc /Fp<abs>\made_cpp.pch /Fopchunit.obj
           pchunit.cpp
           CL.EXE /nologo /c /O2 /Gy /GX /MT /J /FI<abs>\empty.h /Yu<abs>\empty.h /Fp<abs>\made_cpp.pch /IW\src
           /IW\deps\...\d3d9 /Fo<stem>.obj W\src\<unit>
main:      the same with /FIW\build\pch\precompiled.h /YuW\build\pch\precompiled.h /FpW\build\pch\<key>.pch (build.py
pch_flags)
```

**What it means for the maintainer's build decision** (#3750, #3736): this is evidence, not a change. pch4 found the
game was built `/Yu` game-wide, with one setting (the journal entry above), and event.cpp is its "Create" file
(docs/decompiling.md, yc). These 17 units fit that too: they're `/Yu`, but of a precompiled header that holds none of
the game's headers, as if their files used another precompiled header than the game's (a per-file setting in the
original's project, like event.cpp's). A per-unit setting in tools/build.py for them, `/Yu` of an empty header (set A
could also go without `/Yu`), would take 206 to 168 on dd502c04c. None of the 17 holds a count-fragile function (the
list in [11-24-1647
(rooms)](2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md)).
It's the maintainer's call, as tools/ is. It qualifies pch3's "no setting or way of making the precompiled header was
needed" ([11-23-0222](2026-11-23-0222-a-precompiled-inline-reaches-the-back-end-once-the-unit-has-compiled-as-much-as-comes-before-it-in-the-header.md))
for these units: no amount of the unit's own IL released Matrix.cpp's waits, and an empty header does.

**Try:** for a unit whose held functions wait on precompiled inlines (the inline copies emitted after its first own
function) and that no order, include or IL frees, compile it with `GTASA_PCH_FILE` set to an empty header and compare
the object's order and its `.bss` with main's. If the order comes right and the `.bss` stays, it's a candidate for the
list above. pchm's kit is in `~/.cache/gtasa-pc/fm/pchm/kit/`: `sweep.py` compiles a variant for a list of units and
compares each with build/src, `swapcmp.sh` swaps objects in, runs `link7.py --compare` and puts them back, and the
sweeps over all 362 units are `sweep-nopch.txt` and `sweep-empty.txt` beside it.

**Sixteen now (pch2, 2026-11-25, #3258 comment 7167364850; main 7640d1c20).** pch2 measured the list again with
pchm's kit. credits.cpp is out: it has been 0 out of place on main since #4131 moved CCredits::Render's body into
credits.h. Set A is the same 11 units. Set B is five: Quaternion.cpp and VehicleAnimGroupData.cpp change only their
literals' `.rdata` order, PC_PlantsMgr_overlay.cpp's `.rdata` becomes the original's, and font.cpp and TxdLoad.cpp keep
their `.bss` only under an empty `/Yu`. With all 16 under an empty `/Yu`, `link7.py --compare` goes from 146 out of
place in 72 objects to 109 in 57. `.rdata` goes from 303 to 304 of 333 groups, and `.data` (215 of 216), `.bss` (241 of
241) and COMDATs (0 of 16173 from the wrong object) stay. Set A alone with no `/Yu` gives 115 in 62. None of the 16
files has a FAKEMATCH tag, so the list frees no tag. pch6's #4137 has since taken Matrix.cpp from 12 to 9 on main, so
the gain is now about 34 (sum3's estimate, not measured).

Three candidates stay off the list:

- streaming.cpp: its `.bss` needs Streaming.h precompiled. Under no `/Yu`, an empty one or the game's header without
  Streaming.h, six CStreaming statics move after `CurrentGangMemberToLoad`, with or without an edit
  ([11-25-1543 (recursive caller)](2026-11-25-1543-a-precompiled-inline-is-expanded-into-a-recursive-caller-where-the-same-body-read-as-text-is-not.md)).
- script9.cpp: an empty `/Yu` gives #4010's `.rdata` bytes at 85a320-85a334, but IsEntityWithinSearchLight,
  IsEntityWithinAnySearchLight and RenderAllSearchLights go out of place (146 to 149). The setting does that, not the
  edit, so it would trade one tag for three held functions.
- TaskPolice.cpp: CreateSubTask needs no setting. Since #4125 libGTASA's `CModelInfo::GetColModel(idx)` form gives the
  same object (tpr's #4145).

The maintainer's pchm2 found the 17 weren't a separate project, and called an empty `/Yu` "a per-file setting under
another name" ([journal 2026-11-25-1340](../journal/2026-11-25-1340-pchm2-the-empty-precompiled-header-units-arent-a-separate-project.md)).
So the list is evidence for how the original's precompiled header was used, not a build change, and the build
decision stays his (#3750).

Kit gotchas (pch2): pchm's `swapcmp.sh` kept the first backup of each object it swapped, so a stale backup could
survive a rebuild. It put a failed build's streaming.obj back into a matching tree. pch2's copy
(`~/.cache/gtasa-pc/fm/pch2/kit/`) refreshes the backup on every run. `link7.py --compare` refuses a build that doesn't
match, and `--emulate-order` or `--emulate-copies` fails with LNK1243 on hand-compiled objects whose COMDAT layout
differs.

**No other precompiled-header setting either (pchx, 2026-11-25, #3750 comment 7170774523).** pchx tried every way of
making or using the game's precompiled header it could build on all 371 cl 13 units: the 17's missing holds and the
original's holds elsewhere lie on one axis, so nothing game-wide frees the one without the other
([11-25-1846 (one axis)](2026-11-25-1846-no-way-of-making-or-using-the-precompiled-header-frees-the-seventeen-units-without-freeing-the-originals-holds-elsewhere-as-both-lie-on-one-axis.md)),
and a header's `.bss` effect needs its inline bodies precompiled, not only its class
([11-25-1846 (bodies)](2026-11-25-1846-a-headers-bss-effect-needs-its-inline-bodies-in-the-pch-so-a-precompiled-class-whose-bodies-each-unit-parses-breaks-the-bss-as-if-the-header-were-out.md)).
