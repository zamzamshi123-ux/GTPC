# hld5's whole-program hold predictor, P+F+S, puts our order right but for 1,697 of 24,810 functions, and a call to a waiting out-of-line function waits too

Family: tools

**Symptom:** you want to know whether an include move or a body move will hold a function, or free one, before you
build it. The `.pch` offset rule
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md))
and its spread through inlining
([the CAESound file](2026-11-28-1157-a-held-body-holds-every-body-that-inlines-it-so-caesound-holds-each-audio-entity-constructor-and-a-destructor-that-only-calls-doesnt-wait.md))
explain only a small part of where cl 13 writes each function. hld5 measured the rule alone against every unit:
it moves about 200 of the 5,545 functions that plain offset order puts in the wrong place.

**Try:** hld5's predictor (zsrv's scratch `fm/hld5/kit/sim.py`, on the IL of all 354 `/Yu` units from
`il-dump --keep`, dumped by `kit/dumpall.sh` in about a minute at 4-way). The model:

- **Nodes:** the unit's own `ex` bodies, keyed by their `ex` offset, and the `.pch`'s bodies, keyed by their `.pch`
  offset, merged by key.
- **Pass 1** runs in key order. A body waits if:
  - **P:** through inline bodies it reaches a precompiled body whose key is past its own (the offset rule);
  - **F:** it refers to a body that comes later, by a forward call or by inlining a later body;
  - **S:** it refers to a waiting body that is an out-of-line function, or a waiting inline body it can only inline
    (one with no out-of-line copy).
- **The waiting bodies** then come out in key order, round after round, each once everything it refers to is out.
- "Inline" means LINK's `i` flag in either map, a `.pch` body, or a body the object never writes out of line.

Measured against our objects' own COMDAT order (llvm-objdump), on main d1f5cfb50, out of place counted as n minus the
longest increasing run:

| model | out of place, of 24,810 functions in 351 units |
|-|-|
| key order only | 5,545 |
| P alone | 5,337-5,351 |
| P plus S through inline bodies only (hld4's statement) | 5,337 |
| **P + F + S** | **1,697**, with 234 units exact |

Most of the gain is in the forward-call rounds. AEVehicleAudioEntity.obj's 70 functions, over several rounds of F and
S waits, come out exact, and so do both of cheat.obj's tails (the DoCheats run, then VehicleCheat's callers).

- **A correction to hld4's "calls don't spread".** A call to a waiting out-of-line function of the same unit holds the
  caller: cheat's TankCheat waits on VehicleCheat, and AEVehicleAudioEntity's ProcessVehicleFlatTyre on
  PlayFlatTyreSound. A call to a waiting inline body that has its own out-of-line copy doesn't: BeachPartyCheat stays
  put, though ClearVehiclePopulationCheats waits (it calls the later BeachPartyCheat). Inlining a waiting body always
  holds. ~CAESound is defined in AESoundManager.cpp, so it isn't a node of AudioEngine.cpp's and can't wait. That's
  why the model keeps the audio destructors in pass 1, as the black boxes do.
- **Validation.** On AudioEngine.obj and AEVehicleAudioEntity.obj before #4320 (hld3's IL), the model gives our order
  but for 1 and 0 functions, and our order differs from the original's by 7 and 2. On main, the model, ours and the
  original's agree but for AudioEngine's CAEGlobalWeaponAudioEntity(). The chain is CAESound() → CVector() by P (a gap
  of 11,698 bytes in AudioEngine, 13,272 in AEVehicleAudioEntity), then S through every entity constructor. hld3's six
  offset gaps all come out as "ours waits by P, the original doesn't", with hld3's figures: CWeaponInfo() 13,284,
  cover's CPointList() 8,885, fluff's CEscalator() 18,603, watercannon 7,485, IplStore's GetPosition 12,585 and
  Physical's SetNormal 9,970.
- **Where it misses.** Most of the 1,697 are virtual inline bodies that only a vtable reaches (Events 179, TaskBasic 95,
  TaskGoTo 63, the other Task units). cl writes those with their vtable or class, not at their key, and the model
  doesn't cover that yet. Rows in those units are weak. That includes the Bmx and Vehicle virtuals (24 and 46
  mispredicted).
- **What it says about cen7's census** (#3750
  [7238726871](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238726871)). Of the 19 copies
  classed `hold`, only 8 are hold differences: the 6 P gaps above, and 2 forward calls, CAEAmbienceTrackManager() →
  Reset (hld3's) and CEffectUserList() → Flush, which src/Game/Renderer/2DEffect.h:412 defines after the class. 6 are
  held in the original and not in ours: cheat's SetOrientation, script12's IsCamTrackScriptRunning and
  IsCamMoveScriptRunning, and three of MemoryMgr's. The rest are order. 15 of the 18 `pch-hold` copies aren't holds
  by the model, among them AnimManager's CAnimBlendHierarchy setters. Of sml2's 27 "DWARF agrees with ours" pairs
  ([the finder file](2026-11-28-1157-inv-py-lists-a-classs-inline-copies-written-in-the-reverse-of-the-originals-order-and-checks-each-pair-against-libgtasas-dwarf.md)),
  11 are original-side holds and none has a hold-backed include move.

Run `sim.py --unit X --seq` on a unit before a trial build. It prints the predicted order, each body's key, our place
and the original's, and why each body waits. Re-dump the unit's IL first if its includes changed since d1f5cfb50.
None of the holds hld5 explained has a backed include move, so it landed nothing. Each one points to the `.pch`
decision, to a body-order form, or to an include line Android doesn't have.
