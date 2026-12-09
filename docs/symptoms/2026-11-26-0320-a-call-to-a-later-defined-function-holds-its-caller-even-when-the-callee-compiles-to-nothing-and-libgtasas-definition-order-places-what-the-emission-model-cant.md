# A call to a later-defined function holds its caller even when the callee compiles to nothing, and libGTASA's definition order places what the emission model can't

Family: tools

**Symptom:** a function is out of the original's address order (`link7.py --compare`), and #3750's census
([journal 11-25-2100](../journal/2026-11-25-2100-mtx-matrix-cpps-last-two-in-place-and-the-census-after-the-no-pch-units.md))
gives one of two reasons. Either "the model puts it in place, cl doesn't" (`CWorld::CameraToIgnoreThisObject`, 563f40),
or the function is held on a later-defined function that has no code of its own
(`CPopulation::PedMICanBeCreatedAtThisAttractor`, 6110e0, on IsFemale; `CRadar::ClearActualBlip`, 587c10).

**Try:** start from cl 13's emission order, as ord10 modelled it
([11-25-1535](2026-11-25-1535-a-units-emission-order-is-its-il-records-in-order-held-on-a-late-pch-inline-a-later-or-held-own-record-or-an-implicit-member-first-used-there-except-in-a-call-cycle.md)).
cl 13 first emits a unit's functions that need nothing, in definition order. Then it emits the unit's late batch of
header inlines. Last come the waiting functions, in definition order, each once what it calls is out. ol0 (#4168; #3750
86 to 84 of 11735, data rows identical, same bytes) added three rules.

- **Use libGTASA's definition order where the model says "in place".** Take each function's first row with
  `lines.py`. In libGTASA's World.cpp, CameraToIgnoreThisObject (5697) comes right after DoZoneTestForChaser (5664).
  CastShadow (1825), ProcessAttachedEntities (2389) and GetIsLineOfSightSectorListClear (2566) come before it. In that
  order, PC's addresses fall out of cl's passes. GetIsLineOfSightSectorListClear calls CameraToIgnoreThisObject, now
  defined after it, so it waits. CastShadow waits on AdvanceCurrentScanCode, and ProcessAttachedEntities on CPool's
  GetSize and GetSlot. All three come out in the tail. Moving CameraToIgnoreThisObject alone let
  GetIsLineOfSightSectorListClear out early (4 out of place to 5). With all four moved, World.cpp went from 4 to 3. A
  function that belongs in the tail can be defined anywhere before the first-pass function whose place it mustn't take.
- **A call holds its caller even when it compiles to nothing.** PedMICanBeCreatedAtThisAttractor's STRIPM arm called
  IsFemale, which is defined below it, so the function waited. Written out (main's Population.cpp:1232), as `return
  (((CPedModelInfo *)CModelInfo::GetModelInfo(MI))->GetDefaultPedType() != PEDTYPE_CIVFEMALE);`, it is in place, and
  Population.cpp went from 2 to 1. libGTASA inlines no IsFemale there, and that line's `!=` at 2402:79 (libGTASA's
  Population.cpp) fits the form exactly. Without the outer brackets it would be at 78, and with `(CPedModelInfo *)` at
  80.
- **An empty nullsub in a unit's tail is a function inlined as nothing.** ClearActualBlip calls
  CRadar::SetRadarMarkerState. Android's body for it (three unused CPool GetAt lookups) compiles to a bare `ret`, which
  is `nullsub_343` (585fe0) byte for byte. It is held because it uses the template inline CPool::GetAt, and
  ClearActualBlip is held behind it. libGTASA's ClearActualBlip has no rows on its lines 2230 to 2245, between the test
  at 2229 and the first store at 2246. In ol0's trial, Radar.cpp went from 4 to 2. Landing it needs a rename in config
  (the maintainer's call; ol0's trial diff is `~/.cache/gtasa-pc/fm/ol0/radar_trial.diff`). The tell is "nothing refers
  to it" together with a caller that has code-less rows in libGTASA.

The l0s lead for CameraToIgnoreThisObject was its block structure, from libGTASA's line-0 epilogues
([11-26-0320 line 0](2026-11-26-0320-a-reversed-line-0-row-means-androids-text-writes-an-exit-in-more-places-than-the-original-and-line-0-epilogues-mean-another-return-structure.md)).
By itself it moved nothing (86 out of place before and after). The definition order did the work. #4168 keeps the form
because the rows give it and it has PC's bytes. CTaskSimpleKillPedWithCar::ProcessPed (6564a0) stays held: it waits on
header inlines (CVector::Magnitude, CModelInfo::GetColModel(int)) that ours holds to the unit's late batch, and nothing
in its body changes that. Kit: `~/.cache/gtasa-pc/fm/ol0/kit/lateobj.py SOURCE OBJ` (pchx's late.py on any object, such
as try-func `--keep`'s).
