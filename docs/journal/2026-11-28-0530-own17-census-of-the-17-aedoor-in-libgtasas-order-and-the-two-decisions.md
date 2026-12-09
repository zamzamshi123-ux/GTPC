# 2026-11-28: #3750 (own17) census of the 17, AEDoor in libGTASA's order, and the two decisions

**Asked (maintainer, 2026-11-28):** the final build comes from the sources and the original tools only. Re-census the
own functions `link7.py --compare` puts out of place on main (which, why, lever), land what backed changes reach, and
for Wanted's WorkOutPolicePresence and PlayerPed's nullsub_409 prepare the decision (the fix, what backs it, what it
costs) without landing it. uil2 holds AnimManager.cpp, IplStore, pathfind, streaming and carctrl.

**Answer:**
- **17 → 16.** CAEDoorAudioEntity's PlayDoorSound goes last, libGTASA's place, and the unit comes out as the
  original's. Same bytes, `.bss` the same, copies out of order the same.
- Since f21's census (18), #4288 and #4304 placed four (AECollision ReportWaterSplash, AEWeather UpdateParameters and
  AddAudioEvent, `~FxSystem_c`, AEFrontend AddAudioEvent) and put three out (AEDoor AddAudioEvent, CAEVehicleAudioEntity's
  constructor, AEFrontend's, which #4304 placed again).
- Of the 16 left, the two decisions take 16 → 14 together, built and measured below.

**Baseline:** origin/main 05fc11ddc, `matches`: 17 of 11744 own functions out of place in 11 objects (link7 --compare),
cpo2's seq2 391 copies out of order, `.text` in place 0x3fa1ad, LINK 7 image 216,980 bytes differ (patched 214,937).

## The 17 on 05fc11ddc

From ord8's census.py over every game unit, and each unit compiled alone (tpl's unit.py) against the original's
addresses. `ex` and `.pch` offsets are pch5's waits.py on this tree.

| unit | function | kind | lever |
|-|-|-|-|
| AEDoorAudioEntity.cpp | AddAudioEvent(int, CPhysical *) 4dc9f0 | definition order: in libGTASA's order (its :37, 44, 112, 149, 192) both AddAudioEvents call PlayDoorSound ahead of its definition and wait a pass with UpdateParameters, which is the original's run | **landed here** |
| AEVehicleAudioEntity.cpp | `CAEVehicleAudioEntity()` 4f63e0 | `.pch`: the original has it at the head of the second pass, right behind CAETwinLoopSoundEntity()'s copy (4f63b0), after ProcessPlayerGolfCart. libGTASA defines it first (:427), as we do. Its hold was the TwinLoop constructor as a precompiled inline, which went with the AE headers in #4288 | the precompiled header only (AETwinLoopSoundManager.h's bodies in the `.pch`). pcho's decision keeps the list as it is |
| AnimManager.cpp | GetAnimation 4d39f0 | `.pch` | uil2's |
| Timer.cpp | UpdateVariables 5618d0 | `.pch` (CMaths::Min at 0x31a4, the function at `ex` 0x153d: 7,271 bytes short) | none: pchx, Timer.cpp's `.bss` needs `/Yu` |
| font.cpp | PrintChar 718a10 | `.pch` (`??0CRect` at 0xb6cb, `ex` 0x7cd5: 14,838 short; was 19,864) | none: `/Yu` by `.bss` |
| loadingscreen.cpp | RenderSplash 58ff60, StartFading 590530 | `.pch` (`??0CRect` at 0xb6cb, `ex` 0xa637: **4,244 short**, was 15,863 before #4288); StartFading only behind it | no backed include: Android's extra ones are Widget.h (mobile) and three RW SDK headers with no inline bodies |
| replay.cpp | RestorePlayerInfoVariables, RestoreStuffFromMem, FinishPlayback, TriggerPlayback, PlayReplayFromHD | the original's hold (hlb, w7): `??4CPlayerInfo` sits at the original's 45def0 in ours too, but RestorePlayerInfoVariables, its first user, waits for it | none: libGTASA has no replay.cpp |
| TaskAnims.cpp | `~CTaskComplexPlayHandSignalAnim` 61bdf0 | the original's hold, one pass late (hlb) | none found: libGTASA's :728 is our place |
| StencilShadows.cpp | GetStencilShadowDistSq 711160, ...DistSq2 7111f0 | TransformIntoWorldSpace's hold, three more the original had (uk3) | none: PC only, no libGTASA text |
| Wanted.cpp | WorkOutPolicePresence 5625f0 | **maintainer** (below) | |
| PlayerPed.cpp | nullsub_409 60b640 | **maintainer** (below) | |

loadingscreen's gap is now the smallest of the `.pch` ones by far: the AE headers left the `.pch`, so their bodies are
loadingscreen.cpp's own IL ahead of RenderSplash. Another 4,244 bytes of the unit's own IL ahead of it, or `??0CRect`
lower in the `.pch`, frees both functions.

## Landed: AEDoorAudioEntity.cpp

The original's run is Reset, PlayDoorSound, AddAudioEvent(CVector &), AddAudioEvent(CPhysical *), UpdateParameters
(4dc6b0-4dca60). With main's order (Reset, AddAudioEvent(CVector &), PlayDoorSound, AddAudioEvent(CPhysical *),
UpdateParameters), AddAudioEvent(CVector &) waits on PlayDoorSound but AddAudioEvent(CPhysical *) doesn't, so it
came out ahead of it. On main before #4288, CAESound's and CAEAudioEntity's precompiled bodies held it (aeh).
libGTASA defines PlayDoorSound last (:192, after UpdateParameters :149). There both AddAudioEvents call it ahead of
its definition, UpdateParameters calls the held AddAudioEvent, and cl's passes give the original's run exactly.

| 05fc11ddc → this branch | own out of place | copies out of order | `.text` in place | LINK 7 image (patched) |
|-|-|-|-|-|
| measured | 17 → **16** (11 → 10 objects) | 391 → 391 | 0x3fa1ad → **0x3fa3a9** | 216,980 → **216,491** (214,937 → 214,448) |

Own bytes and relocations are the same (ownbytes.py, 5 of 5). bssdump.py: 0 of 473 objects differ. The unit has no
count-fragile function and reads no header differently.

## Decision 1: Wanted's WorkOutPolicePresence (5625f0)

**What's wrong.** Main's order is the original's emission order with no forward calls (ord2, #4017). WorkOutPolicePresence
waits for the unit-end CPool templates and Magnitude, so it comes out after every function of main's first pass, at
RemoveExcessPursuitCops' end (562c40). The original has it in its second pass, between ClearWantedLevelAndGoOnParole
(5625a0) and UpdateCrimesQ (562760): its pass-mates there were held too, and main's order holds none of them.

**The orders measured on this tree** (Wanted.cpp alone, own functions out of place):

| order | own out | which |
|-|-|-|
| main's | 1 | WorkOutPolicePresence |
| main's + `#include "Placeable.h"` after Wanted.h | 3 | RemovePursuitCop(CCopPed *), WorkOutPolicePresence, Update |
| libGTASA's (its Wanted.cpp:59-1238) | 5 | ClearWantedLevelAndGoOnParole, IsClosestCop, ComputePursuitCopToDisplace, RemoveExcessPursuitCops, CanCopJoinPursuit(4 args) |
| libGTASA's + the include | 1 | ClearWantedLevelAndGoOnParole (wnt: nothing in its text can hold it) |
| **the fit: main's, six moved, + the include** | **0** | |

**The fit** (scratch `Wanted.fit-inc.cpp`, backed up in `~/.cache/gtasa-maintainer/own17/`):
- WorkOutPolicePresence, UpdateCrimesQ, CanCopJoinPursuit(CCopPed *, uint8, CCopPed **, uint8 &), IsClosestCop,
  ComputePursuitCopToDisplace and RemovePursuitCop(CCopPed *) move, in that order, to just ahead of ReportCrimeNow.
  Their order among themselves is libGTASA's (:644, 756, 992, 1026, 1105, 1195); their place isn't (libGTASA has
  ReportCrimeNow at :784, ahead of four of them).
- `#include "Placeable.h"` right after `#include "Wanted.h"`. It puts CPlaceable::GetPosition's body ahead of the
  unit's functions, so IsClosestCop and ComputePursuitCopToDisplace wait on it (wnt; the offset gap, 11-25-1428).
  **Nothing backs it**: Android's include list is main's, Wanted's run has no header copies that place it, and pco's
  fitted `.pch` order would lower GetTranslate's offset, against this hold.
- Cost: none in bytes (33 of 33 own functions the same), none in counts (Wanted.cpp has no count-fragile function;
  Placeable.h is in the unit's closure already, so no symbol is added). The unit's copies out of order go 20 → 21.

**For the maintainer:** accept the fit (an unbacked include and an order that is neither main's emission order nor
libGTASA's), tagged or not, or keep Wanted at 1. A FAKEMATCH tag would mean a cleanup issue for an include; no
backed form is known (wnt, w7, this pass).

## Decision 2: PlayerPed's nullsub_409 (60b640)

**What's wrong.** An empty function, PC only, that nothing in the exe refers to (f21). Defined where it is (after
LOSBlockedBetweenPeds), nothing holds it, so it comes out in the first pass (ahead of MovementDisabledBecauseOfTargeting,
609dd0). The original has it in the second pass, between LOSBlockedBetweenPeds (60b550) and
Compute3rdPersonMouseTarget (60b650).

**Forms tried on this tree:**
- **As an empty inline** (the user's ruling for empty inlines: the unit's copy backs a use), defined in PlayerPed.cpp
  and called from Compute3rdPersonMouseTarget: cl compiles the inline at its definition, in the first pass, wherever
  it's defined (tried at its place and right ahead of Compute3rdPersonMouseTarget). The own count goes 1 → 0 only
  because it's then a copy (copies 143 → 144): it's still in the wrong place, so this changes nothing for LINK. A
  PlayerPed.h inline wasn't tried: no header or DWARF declaration fits it (f21), and it would cost every PlayerPed.h
  reader symbols (#2889/#2890 broke 5f8180 that way).
- **A dead call that holds it** (h0's form): the body `if (0) LOSBlockedBetweenPeds(NULL, NULL);`. It comes out at
  60b640, PlayerPed goes 1 → 0, the bytes are the same (68 of 68), copies the same, no count-fragile function
  involved. It's #4216's class: dead code whose only proof is the emission order, so it's a FAKEMATCH (#4216) unless the
  user extends class K. Which call is unprovable: any later or held own function works.

**For the maintainer:** the tagged dead call under #4216, or nullsub_409 stays out. Under "flip LINK 7 only at 0
functions out of order" (sources-only LINK), leaving it means the switch waits on it for ever, since no text exists.

## Both decisions, built

On 05fc11ddc with this branch's AEDoor commit, plus the Wanted fit and nullsub_409's dead call (scratch patch
`trial-wanted-nullsub409.patch`, not landed): `matches`; own 16 → **14** (10 → 8 objects); copies 391 → 391; `.text`
in place 0x3fa3a9 → 0x3fc199; LINK 7 image 216,491 → **208,841** (patched 214,448 → 206,798), so the two together are
worth 7,650 bytes; `.bss` 0 of 473 objects differ; ld relink `matches`.

## Method (scratch `~/.cache/gtasa-maintainer/own17/`)

- `census.py - src/...cpp` (ord8's) for the list, `unit.py SRC` (tpl's) for one unit's order against the original's
  addresses, `probe.sh SRC PYEDIT` for an edited copy, `ownbytes.py` for the bytes, `pch5/waits.py` for the offsets.
- `wfit.py` writes the Wanted fit, `wlib.py` libGTASA's order (cpo2's reord.py).
- `measure.sh TAG [nobuild]`: build, seq2, `link7.py --compare`, `build.py --link-only --link7`, bssdump against the
  baseline, ld relink.

Gates: see the pull request.
