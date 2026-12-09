# 2026-11-27: #3751 (stb) the stubs' header inlines, named from the DWARF, and their uses for the maintainer

**Asked (maintainer, 2026-11-27):** take pchc's 16-byte stubs (docs/symptoms/2026-11-27-1141-*). For each one, name
the header inline it is and find a real use in our sources, then land whole units. List any stub whose only use would
be invented.

**Answer:** no stub has a backed use, so nothing in the build changes. Four are named from libGTASA's DWARF. Two of
them, both of PedIntelligence's, place all 102 of its copies in a scratch trial, but only with invented calls and a
count payment in PedGroup.cpp. Those are the maintainer's to rule on.

**Baseline:** origin/main d9ebb717a, `matches`, measured as pchc did: 1,126 copies out of order, 18 own functions,
471,508 / 467,817 bytes differ (compact / patched) in the LINK image. This entry changes only docs/.

## Done

How the stubs were named (the [symptom](../symptoms/2026-11-27-1330-a-stub-at-a-header-inlines-place-is-named-by-the-dwarfs-declaration-lines-and-its-use-by-a-no-location-local.md)):
the DWARF's declaration lines give each in-class body's length, libGTASA's symbols show which declarations have no
code, and the stub's bytes give the signature.

| stub | the inline | evidence | use |
|-|-|-|-|
| PedIntelligence 5feba0 `xor al, al; ret 4` | `bool CVehicleThreats::IsThreat(const CVehicle &) const` | PedIntelligence.h:693, between CSexyPedScanner's and CNearbyFireScanner's copies | inferred only: ScanForVehicleThreatEvents (PedIntelligence.cpp:2324-2356) has no code and keeps `vPedPos` and `int i` with no location |
| PedIntelligence 5fec80 `ret` | `void CDecisionMaker::ClearDecisions()`, empty | :1032-1035 is a declaration, `{`, `}` and a blank. `~CDecisionMaker` (:1024) is script's 4634c0, which CDecisionMakerTypes() hands to the vector constructor | none in any text |
| script 4633d0 `xor eax, eax; ret` | `static uint32 CTimer::GetDebugTimer()` | Timer.h:96, right after GetTimeElapsedInMillisecondsNonClipped (:87), and neither Android's header nor ours declares it | inferred only: CTheScripts::Process keeps `UInt32 Timer` (script.cpp:3823) with no location |
| tag 49cc10 `ret` | likely `static void CTagManager::CreateTagPipeline()` | tag.h:56, private, no code anywhere. gpTagMaterialPipe is never set, and tag.h comes first in tag.cpp | none |

**Trial, PedIntelligence** (scratch, restored): IsThreat `{ return false; }` with pchc's loop in
ScanForVehicleThreatEvents, ClearDecisions `{}` with a call at the top of `LoadDecisionMaker(const char *,
CDecisionMaker &)`, and the two matched rows renamed.
- Copies out of order: 1,126 → 1,024. All of PedIntelligence's 102 are placed (unitorder: 116 → 14 of 164 moved).
- Own functions: 18, the same.
- The build doesn't match. PedGroup.cpp's 5f8180 differs by 9 bytes, because the two bodies move PedIntelligence.h's
  readers' symbol numbers and 5f8180's window is -4..+1. So landing this also needs a backed count payment.

**Not named** (the candidates are in the symptom's method; none has a declaration that fits in the DWARF window):
- script 4634f0, 463530 and 4650e0. 4634f0 sits after CDecisionMaker::SetDefault: CDecisionMakerTypes' `~`, Init and
  Flush (:1150-1166) have bodies and no code, but they aren't empty by their line counts. 4650e0 sits between
  CDecisionMaker() and CDecisionMakerTypes() in the late run, at ~CDecisionMaker's place.
- streaming nullsub_212 and EmptyStreamingFunction1, 2 and 3. Android's streaming.cpp calls nothing ours lacks but
  CStreamingInfo::SetNext and SetPrev and mobile code, so the uses aren't in its text.
- Main EmptyMainFunction1, ahead of Camera.h's UpdateViewMatrix. Camera.h's candidates (`~CCam`,
  `~CCamPathSplines`) are already ours.
- Frontend's two. The first could be `CMousePointerStateHelper::Init` (Pad.h:72, no code, and our header says nothing
  calls it), but no text calls it. The second follows Pad.h's mouse JustDowns, and nothing empty is declared there.
- phones nullsub_234, TimeCycle ReturnFloat, and StencilShadows' StencilShadowsReturnThis and nullsub_449. The last
  two are an empty constructor and an empty void, the pattern of a second class defined in the .cpp with no objects.

## For the maintainer

1. IsThreat's call in ScanForVehicleThreatEvents and GetDebugTimer's `Timer = CTimer::GetDebugTimer();` in
   CTheScripts::Process both rest on a DWARF local with no location. Do they count as backed uses, or as FAKEMATCH
   reconstructions under a cleanup issue?
2. ClearDecisions has no use in any source. PedIntelligence's 102 copies need it and IsThreat both, plus a PedGroup.cpp
   count payment.

## Next

- If (1) is accepted, price PedGroup.cpp's payment with `count-windows.py --only PedGroup.cpp`. The bodies are about
  2 symbols each.
- GetDebugTimer is a new Timer.h declaration, so it costs every Timer.h reader a symbol. Map the count windows first.
- Scratch: scratchpad/stb/, backed up to ~/.cache/gtasa-maintainer/stb/. The tools are `dwindex.py` (+ `hw.py`),
  `objtext.py`, `near.py`, `dwcls.py`, `measure.sh` and the trial `apply_pi.py`.
