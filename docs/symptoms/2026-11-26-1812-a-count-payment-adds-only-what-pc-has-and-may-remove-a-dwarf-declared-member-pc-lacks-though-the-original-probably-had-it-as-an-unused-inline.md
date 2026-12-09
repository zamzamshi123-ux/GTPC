# A count payment adds only what PC has, and may remove a DWARF-declared member PC lacks, though the original probably had it as an unused inline

Family: tools

**Symptom:** a header inline's body belongs in its header, where the original's copies put it, but adding it costs the
fragile units symbols they have no room for. #4195's nine bodies were kept out of their headers for this: four scanner
`GetTimer()`s and GetPedDecisionMakerTypeInGroup (PedIntelligence.h), GetUsesCollisionRecords (Physical.h), and two
mouse getters and `~CPad` (Pad.h). The headers also have declarations that libGTASA's DWARF has and PC doesn't. Earlier
passes added those as payments, so they look like the backed kind, which can't be removed.

**Try:** pay in both directions, under the rules as they stand.
- **What a payment may add.** "A payment may only declare things PC has: code, data or a symbol in the exe" (Almamu's
  agent, for the maintainer, on #3905 at 2026-11-23 13:10Z). docs/decompiling.md:3768 has it as "Only declarations of
  things PC has count (maintainer, 2026-11-23)". It narrowed the 2026-11-19 ruling ("paid with declarations Android or
  libGTASA's DWARF has"), and no current rule protects a DWARF declaration PC has nothing of.
- **What a payment may remove.** A declaration of a function PC doesn't have (rmd's negative payments,
  docs/decompiling.md:3170). The merged precedents: #3949 (rmd, 63 libGTASA declared-only), #3905 (hdr3, 45, including
  Camera.h's `CCamera::ProcessTestBed`), #4122 (ord8, from the maintainer's own fleet: Vector.h's FromDivide, "the DWARF
  lists them as members", LinkList.h and others) and #4125 (tse, CEntitySeekPosCalculatorVehicleId, "which Android
  and the DWARF declare").
- **Pay in the header itself** (pay, #4202, which closed #4195). Each header pays for its own moves with removals, so
  every reader gets the same net shift and no room has to stretch:
  - PedIntelligence.h: +10 (the four GetTimer()s and GetPedDecisionMakerTypeInGroup) and -10 (CPedIntelligence's
    ResetStaticCounter, SetNextEventResponseSequence, GetTaskPrimarySimplest, GetTaskDefaultSimplest,
    ActivateEffectScanner, DeActivateEffectScanner, IsAttractorScannerActivated and PauseEffectScanner): net 0;
  - Physical.h: +2 (GetUsesCollisionRecords) and -3 (GetAirResistance, GetElasticity, GetBuoyancyConstant): net -1;
  - Pad.h: +6 (`CMousePointerStateHelper::GetLeftAndRightInverted` and GetUpAndDownInverted, `~CPad`) and -6
    (Get{Right,Middle}MouseButtonJustUp, GetMouseWheel{Forward,Backward}JustUp,
    Get{First,Second}XButtonMouseButtonJustUp): net 0.

  The fragile readers of PedIntelligence.h and Pad.h all read Physical.h, so il-dump showed -1 after the headers in all
  14. The rooms moved by one: PedGroup -3..+2, ControllerConfig -6..+6, Stats -4..+4, Camera -3..+9. Own plus copies
  went from 1138 to 1131 (Pad 9 to 7, Physical 13 to 12, PedIntelligence 32 to 28), with the same bytes and link7 42.
  The notes are main's Physical.h:128-129, PedIntelligence.h:972-975 and Pad.h:458-459.
- **Check each removal against everything** (pay's `fm/pay/kit/absent.py`, aud86's checks of the 17): no config/ row
  under any spelling, no reference in src/, no symbol in any build object, no defined or UND symbol in libGTASA, and
  "undefined" in every libGTASA unit (declaration DIEs only). aud86 also scanned the exe for the Physical.h three's
  bodies (`fld [ecx+98h]`/`9Ch`/`A0h`, `ret`): 0 hits, against GetMass's and GetTurnMass's copies found at 4745b0 and
  4745d0. `git log -S` dates each to a count payment: #2500 (solo80), #3496 (cnt) and #3545 (pay4, under issue
  #3499). Nothing those PRs paid for was undone (GetVehicleMouseLook is still main's Pad.h:325, and try-func, perobj
  and cwprobe agree with main).

**The caveat** (aud86): the rules allow these removals, but the evidence says the original's headers had all 17
members, probably with bodies. The payment balances the count. It doesn't rebuild the original's text.
- libGTASA's DWARF declares all 17 in the shared header, so the original's header had the names.
- libGTASA's Pad.h puts the six JustUps on the same 4-line spacing as the JustDowns with bodies around them (its
  decl_lines 621 to 674, every 4 lines, with used inlines and "undefined" members alternating). A declaration with no
  body doesn't take 4 lines.
- libGTASA's Physical.h three (:179, :181, :183) sit in one-line slots between one-line inline setters, and its
  PedIntelligence.h eight (:1365 to :1466) among one-line inlines.
- Three members fit the same pattern and are "undefined" in libGTASA, yet PC has their inline copies:
  GetUsesCollisionRecords (libGTASA :192), GetCollisionScanner (:1431) and GetPedDecisionMakerTypeInGroup (:1314). So
  libGTASA's "declared, never defined" also fits an unused in-class inline, which no unit emits.
- Nothing calls any of the 17 in either build. ControllerConfig's GetIsMouseButtonJustUp writes each test out, in PC's
  source and in Android's, which is why the two can't be told apart.

So "PC has no function" holds, and "PC's source had no such member" doesn't follow from it. Under "readable is enough"
the result needs no tag. Whether rmd's rule should skip members whose libGTASA line spacing shows a body is the
maintainer's call.

**What's left to pay with** (pay's `fm/pay/absent-after.txt`): Pad.h has 41 symbols of PC-absent, libGTASA
declared-only members (StartButtonJustDown onwards, DPadLeftJustUp onwards, the GetDebugCamPCOn group, the
LaneCorrection, GetWheelie and GetStoppie group, the Cranes and FadeOut pairs, the arrow JustUps). PedIntelligence.h has
14 (`CVehicleScanner::ms_fRadius`, `CAttractorScanner::DeActivate` and IsActivated, `CVehicleThreats::IsThreat` and
ClearThreats, CInterestingEvents' Get and Set of IgnoreEventsBehindPlayer and EventRadius, `CDecisionMaker::ClearDecisions`
and others). Members named Activate, Pause, Init or Flush need a check by hand, as their names are common words.
Physical.h has none. The wider pool is `fm/pay/absent-all.txt`.
