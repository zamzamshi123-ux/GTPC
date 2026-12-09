# 2026-11-27: #3751 (stb) PedIntelligence's two stubs are IsThreat and ClearDecisions, so its 102 copies come out in order

**Asked (maintainer's ruling, 2026-11-27):**
- A libGTASA DWARF local with no location counts as a backed use. So IsThreat's loop in ScanForVehicleThreatEvents
  lands untagged.
- ClearDecisions' call has no evidence, so it lands as a FAKEMATCH under a cleanup issue.
- Pay the count fallout with backed changes. Land PedIntelligence first.

**Answer:** done, with the same bytes.
- Copies out of order: 1,058 → 956.
- Own functions out of place: 18, the same.
- LINK image: 448,806 → 448,810 bytes differ (compact), 445,115 → 445,119 (patched). `.text` in place
  0x3ca53e → 0x3ca547.
- Paid by leaving out three declarations that PC has no function for.

**Baseline:** main add19b81e, `matches`. Measured with cpo's seq2.py, `link7.py --compare` and
`build.py --link-only --link7`.

## Done

- **PedIntelligence.h:**
  - `CVehicleThreats::IsThreat` gets its body, `{ return false; }`. PC's copy is 5feba0, `xor al, al; ret 4`, and
    libGTASA's DWARF declares it at :693.
  - `CDecisionMaker::ClearDecisions` gets its empty body. The DWARF's :1032-1035 is a declaration, `{`, `}` and a
    blank, and PC's copy is 5fec80.
  - The free stubs `PedIntelligenceReturnFalse` and `nullsub_402` go, and their matched rows are renamed to the
    inlines' names.
- **The uses:**
  - ScanForVehicleThreatEvents loops over the vehicles testing IsThreat. Backed by the DWARF's `int i`
    (PedIntelligence.cpp:2335), which has no location, in a function that has no code on either platform.
  - `decisionMaker.ClearDecisions();` at the top of `LoadDecisionMaker(const char *, CDecisionMaker &)`. This is
    FAKEMATCH #4255, as no source says where the call was.
- **The count:**
  - The two bodies moved PedIntelligence.h's readers by about +2. That broke PedGroup.cpp's 5f8180 (window -6..-1 with
    the change) and Camera.cpp's 51a740 (-6..-2).
  - The payment is three declarations, all in PedIntelligence.h: `CVehicleThreats::ClearThreats` and
    `CAttractorScanner::DeActivate` and `IsActivated`. The DWARF declares all three, and none has a function in the
    exe, a caller, or code in libGTASA. That is the class of PedIntelligence.h's earlier payment for
    ActivateEffectScanner and its group.
  - Every count-fragile reader is inside its window at the -3 this gives: AEPedSpeech -5, AEPoliceScanner,
    carai/carctrl, Camera, Init_overlay, train (-4 +6 apart from -5) and EventHandler -10.

## After merging main f5373deff

All gates were run again and pass. Copies out of order are 939, own functions out of place 18, and the LINK image
differs by 446,487 / 442,796 bytes.

## Next

- script's GetDebugTimer. Timer.h is in precompiled.h, so its body costs every unit symbols. PedGroup.cpp and
  Camera.cpp have the least room left.
- The other stubs (docs/journal 2026-11-27-1331).
