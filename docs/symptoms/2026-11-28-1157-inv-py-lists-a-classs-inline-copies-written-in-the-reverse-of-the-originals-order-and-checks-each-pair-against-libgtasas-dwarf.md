# inv.py lists a class's inline copies written in the reverse of the original's order, and checks each pair against libGTASA's DWARF

Family: tools

**Symptom:** copies left out of order that need no new symbol and no include line: two members of one class whose
copies sit in one object in the reverse of the original's order. A member moved inside its own class changes no
count, so these are the cheapest moves left, if the DWARF backs them.

**Try:** sml2's finder, zsrv's scratch `fm/sml2/kit/inv.py EMU.map REAL.map`. For each object it pairs the inline
copies of the same class that ours writes in the reverse of the original's order (LINK's `--emulate-order` map
against the real one). It looks up both members' declaration lines in every subprogram DIE of libGTASA's DWARF
(`t/dw-all.txt`, demangled with c++filt), and labels the pair `DWARF=orig`, `DWARF=ours` or `?` (no single line for one
of them). `invx.py` does the same across classes. On main cd9f04a8d it found 69 pairs (`t/inv.txt`):

- **18 `DWARF=orig`:**
  - 5 pairs from three members, which #4318 (7c3740ae2) moved to their DWARF places:
    - CVehicle::GetIsLawEnforcer after SetVehicleCreatedBy (libGTASA's Vehicle.h:768), so carai's 41bdd0 SetEngineOn,
      41be00 GetVehicleCreatedBy and 41be10 GetIsLawEnforcer sit at the original's addresses;
    - CVehicleModelInfo::SetComponentsToUse ahead of GetComponentsUsed (libGTASA's VehicleModelInfo.h:423), for garages' 447080,
      447090 and 4470a0;
    - CVehicleModelInfo::GetWheelScale between GetWheelPosn and GetWheelModelId (libGTASA's :343), for Automobile's 6a06f0 and
      6a0710.

    Android has the same order for all three. All are public and non-virtual, and each has one decl_line on both
    arches (aud126, #3750 [7237948391](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7237948391)).
  - 12 in streaming.obj, on CPopulation's group getters and CWorld's GetLodPtrList: its stubs are blocked.
  - 1 in carai.obj, CTimer's GetTimeElapsedInMilliseconds against GetTimeStep: precompiled Timer.h's documented order.
- **27 `DWARF=ours`:** hld5 found 11 of them are holds in the original that ours doesn't have: script12's
  IsCamTrackScriptRunning and IsCamMoveScriptRunning (6, a `.pch`-order difference), Bmx's FindWheelWidth (2) and
  Vehicle's GetHeightAboveRoad (3, weak). 9 are EventHandler's ClearTaskEventResponse, which is late with no hold on
  either side: its callee isn't inline, so no hold explains it (sml2). The rest are order, or not in our object.
- **24 `?`:** dfp sorted them with libGTASA's definition DIEs
  ([the definition DIE file](2026-11-28-1157-libgtasas-definition-dies-say-where-a-body-sits-apart-from-where-its-declared-and-most-pairs-with-no-single-dwarf-line-were-overloads-or-folded-constructors.md)).
  Only CRect's 2 and CPathNode's 4 were declarations with bodies after the class.
- **Across classes** (`invx.py`): the one hit is PtrList's Remove functions, and their definitions agree with ours.

#4318 took seq3 317 → 314 (carai 6 → 5, garages 1 → 0, Automobile 3 → 2; sml2's report said 7 → 6 for carai, aud126
corrected it) and strict byte-exact 16,174 → 16,182, with 0 lost. Every 64-shift cwprobe map was identical, and the
non-comment lines of both headers are the same multiset as before. Nothing held the old places: two came from #4234's
`cpo` tool, which read only a class's first entry, and SetComponentsToUse's from #1106. dat8's `.bss` note above
SetRemapTexture doesn't reach it, as its static `ms_compsToUse` is in `.data`. Run inv.py on fresh maps after each
round. A pair it marks `DWARF=orig` still needs a check that no hold or count note is on it.
