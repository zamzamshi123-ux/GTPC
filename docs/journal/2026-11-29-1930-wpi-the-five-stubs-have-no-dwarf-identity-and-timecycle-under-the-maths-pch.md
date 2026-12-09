# 2026-11-29: #3751 (wpi) the five WP-I stubs have no DWARF identity, and TimeCycle comes out in place under the maths .pch

**Asked (maintainer, cpo7's WP-I, #3751 [7260354499](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7260354499)):**
find each of these stubs' identities in libGTASA's DWARF, as gen2 did for 502ee0 (#4381), and land what fits:
- script nullsub_236 (4634f0) and nullsub_238 (4650e0);
- phones nullsub_234 (453df0);
- AnimManager 4d38d0 (`AnimManagerReturnZero`);
- TimeCycle 55f450 (`ReturnFloat`).

A stub with no match stays as it is, listed.

**Answer:**
- None of the five has a DWARF identity whose declaration, signature, bytes and place all fit, so no name changes.
- One stub's place still landed. Under the maths `.pch`, with ReturnFloat defined right after `#include "TimeCycle.h"`,
  TimeCycle.obj's run comes out as the original's: copies 175 → 173, LINK 7 image -72. It needs a ruling, because it
  adds TimeCycle.cpp to `MATHS_PCH_UNITS`, so the PR is a draft.

## Done

### The search

I rebuilt a signature index of every subprogram DIE in libGTASA's DWARF dump, with file, line, class, return type,
parameters and `this` (scratch `dwsig.py`). I queried it for each stub's bytes:
- `ret`: a void member with no parameters, a destructor, or a cdecl void;
- `xor eax, eax; ret`: an int, bool or pointer returning 0;
- `fld [esp+4]; ret`: a cdecl `float f(float)` returning its argument.

I kept only the declarations libGTASA has no code for (stb's libsyms), across every header the unit parses, not only
the stub's own window. Then I checked their places in the original's run, with pchc's unitorder.py for our order.

| stub | bytes | candidates | verdict |
|-|-|-|-|
| script 4634f0 | `ret` | PedIntelligence.h :1052-:1370 (the window between SetDefault and FindTaskPrimaryByType): `~CDecisionMakerTypes` :1150, `Init` :1157, `Flush` :1162 (no code on Android, none on PC), and CDecisionMakerTypesFileLoader's constructor and destructor (:1272/:1273, never instantiated) | **no match**. The three CDecisionMakerTypes members have one- or two-statement bodies by their line gaps, so they aren't empty. A destructor of a class with CDecisionMaker members wouldn't be a bare `ret`. |
| script 4650e0 | `ret` | in the late run, between CDecisionMaker() (4650a0) and CDecisionMakerTypes() (4650f0), so most likely an inline that only CDecisionMakerTypes() uses | **no match**. A lead: libGTASA's out-of-line `CDecisionMakerTypes()` (`_ZN19CDecisionMakerTypesC2Ev`) has a line inside its loop, PedIntelligence.h:1235, with no code and no local (lines.py). That's a comment or a call to an empty inline. The only empty CDecisionMaker member, ClearDecisions, is PedIntelligence.obj's 5fec80 (FAKEMATCH #4255), and script.obj links first, so it can't be both. |
| phones 453df0 | `ret` | after Pad.h's EnableControlsPhones (:819). Pad.h :820-:823 are flag setters. Later headers have ServiceTalking, SetJump, SetPedPositionInTrain, DebugMarkVisiblePeds, ResetHavocCaused, CheckBuildingOrientations and others with no code | **no match**. phones.cpp calls none of them in Android's text or ours, and Android's only call ours lacks is SetMoveState (`ret 4`). |
| AnimManager 4d38d0 | `xor eax, eax; ret` | after AnimManager.h's CAnimBlock::SetName (:49), ahead of `??_E` CAnimBlendAssocGroup. Every no-code int, bool or pointer getter in the anim headers, AnimManager.h and the headers the unit reads after them returns a member | **no match** |
| TimeCycle 55f450 | `fld [esp+4]; ret` | the one no-code `float (float)` in reach is **`CMaths::NormalizeMultErr(float)`** (Maths.h:79, next to MultNorm :78, which TimeCycle's Interp helpers use on Android). Our Maths.h leaves it out as LinkList.h's count payment. | **signature fits, no use**. No text calls it. Given an identity body and a call, its copy lands after Clock.h's copies under the main `.pch` (measured), not ahead of them as the original has it. It does land ahead of them under the maths `.pch`, but that needs a Maths.h body (it moves every unit's counts) and an invented call. Not landed: ReturnFloat keeps its name. |

The only other `fld [esp+4]; ret` slot in the exe is 7edc50, in RenderWare.

### Landed: TimeCycle.cpp under the maths .pch, ReturnFloat after TimeCycle.h

**Layout.** The original's TimeCycle run is:
- CColourSet() 55f440;
- ReturnFloat 55f450;
- CClock::GetGameClockSeconds 55f460;
- CClock::GetMinutesSinceMidnight 55f470;
- then the own functions from CColourSet(int, int) 55f4b0 on.

Ours had Clock.h's two copies ahead of ReturnFloat.

**Measured with one-unit compiles** (unitorder.py, main 06c982972). These are moved copies of TimeCycle's 4 in-run copies:

| `.pch` | ReturnFloat where it was | ReturnFloat after `#include "TimeCycle.h"` |
|-|-|-|
| precompiled.h (main) | 2 | 2 |
| empty | - | 1 (CTimeCycleBox()) |
| none | - | 1 (CTimeCycleBox()) |
| maths | 2 | **0** |

**Why only the maths `.pch` works.** Under the main `.pch`, Clock.h is precompiled, so its copies come out as soon as the
unit's IL catches up, ahead of any own definition. Under the maths `.pch`, TimeCycle.cpp parses Clock.h itself, after
ReturnFloat. The maths headers stay precompiled, which keeps CTimeCycleBox() in place.

This agrees with zsrv's `pcg` (#3751, 18:43Z): TimeCycle is among the units its `m1` (maths headers first) helps.

**The change:**
- tools/build.py: TimeCycle.cpp joins `MATHS_PCH_UNITS`, with its numbers.
- src/Game/Core/TimeCycle.cpp: ReturnFloat moves to right after `#include "TimeCycle.h"`, with a layout comment. This
  is definition order fitted to the original's layout, untagged (the maintainer's ruling of 2026-11-28 12:43Z).
- No header changes, so no other unit's counts move. ReturnFloat keeps its invented name and its "real name unknown"
  comment.

**Full build, on main c075065af (after merging it):**
- build `matches`, and so does the ld relink;
- seq2 copies **175 → 173**: TimeCycle 2 → 0, nothing else moved;
- own 0 = 0;
- LINK 7 image **28,609 → 28,537** (patched **27,063 → 26,991**), -72;
- `.text` objects at the original's address 829 → 830;
- `.bss`: 0 of 473 objects differ.

The gates are in the PR.

## For the maintainer

1. **TimeCycle.cpp on `MATHS_PCH_UNITS`.** This is the list change the PR needs ruled on, the same kind as the list's
   2026-11-29 "Accept, listed with evidence". The evidence is the table above.
2. **CMaths::NormalizeMultErr** is the only DWARF candidate for 55f450. Naming the stub after it would need a Maths.h
   body (counts in every unit, and it's LinkList.h's payment) and an invented call in TimeCycle.cpp. I don't recommend
   it unless a use turns up.

## Next

- 4650e0: if a text or DWARF source ever says what CDecisionMakerTypes()'s line 1235 was, that names the stub.
- AnimManager and script also want Timer.h later in the `.pch` (pcg's `tlate`). That's pcg's lead, not a stub identity.
- Kit: scratchpad/wpi/, backed up to ~/.cache/gtasa-maintainer/wpi/:
  - `dwsig.py` and `q.py`: the DWARF signature index and its queries;
  - `stubs.py`: every slot in the exe with a given stub body;
  - `sweep.py`: moves a stub across every include line under each `.pch` list;
  - `clockmaths.py`;
  - `measure.sh` and `gates.sh`.
- Nothing under `../gtasa-android/build/ref/` was opened.
