# 2026-11-27: #3751 (stb2) Frontend's Init stub, CopPed in DWARF order, and the stubs that are left

**Asked (maintainer, 2026-11-27):**
- Name and land the remaining 16-byte stubs that are header inlines, but only where the header isn't in precompiled.h.
- Place CopPed's and AEVorbisDecoder's `??_G`.
- Land whole units, with backed count payments only.

**Answer:**
- One stub is landed: Frontend's 572d90 is `CMousePointerStateHelper::Init` (Pad.h). Its call is FAKEMATCH #4262.
- CopPed's `??_G` is placed by putting CopPed.cpp's definitions in libGTASA's DWARF order.
- The other stubs aren't named. Each one's reason is below, and so is the list of those bounded by precompiled headers.
- AEVorbisDecoder's `??_G` isn't placed. The only explanation that fits has no evidence.

**Baseline:** main 4ec7bfd33, `matches`. Measured with cpo's seq2.py, `link7.py --compare` and `build.py --link-only --link7`.

| | main | this |
|-|-|-|
| copies out of order (seq2) | 730 | 720 |
| own functions out of place | 18 | 18 |
| `.text` in place | 0x3d6df4 | 0x3d6eaa |
| LINK image bytes differ (compact / patched) | 394,113 / 390,606 | 393,958 / 390,451 |
| data layout by input section group | | the same |

By object: Frontend 13 → 4, CopPed 1 → 0.

## Done

- **Frontend 572d90, `void CMousePointerStateHelper::Init() {}`.**
  - libGTASA's DWARF declares Init at Pad.h:72 and has no code for it anywhere. Pad.h isn't in precompiled.h.
  - In the original, the copy sits between text.h's copies (572d70-572d80) and SetUpAndDownInverted (Pad.h:77,
    572da0). `ret` fits a void member with no parameters.
  - No text calls Init, and no DWARF DIE refers to it. The call is `MousePointerStateHelper.Init();` in
    SetDefaultPreferences' SCR_CONTROLLER_CONFIG_PC case, tagged FAKEMATCH #4262.
  - The row is renamed, and the free stub EmptyFrontendFunction1 is gone.
- **Frontend.cpp includes text.h ahead of Pad.h,** as the original's copy order has it.
- **The count:**
  - Init's body moves Camera.cpp's numbers by +2 (Process_DW_HeliChaseCam's statics, il-dump), which broke 51a740
    and 55a780.
  - The payment gives back two of #3499's three payment declarations: `CPad::LaneCorrection` and `GetWheelie`. The
    DWARF declares both (Pad.h:739-740), no libGTASA unit defines them, PC has no function for them, and nothing calls
    them. The build matches.
- **CopPed.cpp's definitions are in DWARF order**, which is Android's too: ctor :87, dtor :275, ProcessControl :302,
  SetPartner :568, AddCriminalToKill :579, RemoveCriminalToKill :640, ClearCriminalsToKill :651.
  - The destructor now calls ClearCriminalsToKill ahead of its definition, so it waits a pass.
  - `??_G` is made in pass 2, so it comes out after ProcessControl, as in the original (5de2c0). The bytes are the same.

## Tried, not landed

- **phones.cpp with Pad.h ahead of AnimBlendAssociation.h:** no copy moved, and CPhoneInfo::Update went out of place
  (own functions 18 → 19).
- **AEVorbisDecoder:**
  - The original has the destructor first, the constructor last and `??_G` after the constructor. Ours has `??_G`
    right after the destructor: an out-of-line destructor defined first is the anchor (aud108's c1).
  - Only one form fits: a destructor that is an inline copy nothing calls directly, so it isn't an anchor. The unit is
    PC only, with no DWARF, so that form would be invented.
- **AEWMADecoder's Func502ee0 (`ret 8`):** the original has `??_G` ahead of Initialise and Func502ee0. So both were in a
  later pass, which an empty own function can't be. Func502ee0 is most likely an inline whose only use is in a held
  Initialise. No text says which.

## Stubs left, and why

Precompiled (their header, or both neighbours' headers, are in precompiled.h, so a body costs every unit; stb measured
18 → 43 own functions for Timer.h):
- script 4633d0: `CTimer::GetDebugTimer` (Timer.h:96).
- Main EmptyMainFunction1: likely `CDraw::InitialiseFog` (Draw.h:57).
- tag 49cc10: likely `CTagManager::CreateTagPipeline` (tag.h:56).
- streaming nullsub_212: between `_sqrtf` and Maths.h's CMaths::Floor.
- streaming EmptyStreamingFunction1: after Streaming.h's RequestAnimations (:383). The one-line declarations
  :384-394 follow it.
- script 463530: after Streaming.h's EnableStreaming (:261), ahead of TaskBasic.h.

Not precompiled, but not named:
- **Frontend 572e90:** after Pad.h's GetRightMouseButtonJustDown (:629). Everything Pad.h declares from :633 to :684
  is a 4-line body, so none is empty.
- **phones nullsub_234:** after Pad.h's EnableControlsPhones (:819). :820-823 are flag setters, not empty.
- **streaming EmptyStreamingFunction2 and 3:** after TimeModelInfo.h's GetTimeOff (:29) and ahead of Renderer.h
  (precompiled). TimeModelInfo.h's next bodiless declaration, SetOtherTimeModel, would be `ret 4`. streaming's copy
  order is mostly include and precompiled-header order (it builds as `.original`), so this unit wants pchc's work
  first.
- **TimeCycle ReturnFloat (`float f(float)`):** nothing in TimeCycle.h's DWARF has that signature.
- **StencilShadows' StencilShadowsReturnThis and nullsub_449:** the unit is PC only, with no DWARF, and a class for them
  would be invented.
- **script 4634f0 and 4650e0:**
  - 4634f0 sits between PedIntelligence.h's CDecisionMaker::SetDefault (:1052) and FindTaskPrimaryByType (:1370). The
    DWARF's bodiless candidates there, `~CDecisionMakerTypes` :1150, Init :1157 and Flush :1162, are 5-7 line bodies.
  - 4650e0 sits in CDecisionMakerTypes()'s late run.
- **Game.obj 53c4d0-53c540:** four copies named as `std::allocator<const CTask *>` members. Their bytes are a `delete`
  thunk with `ret 8`, a tag return, `ret` and `ret 4`, and they sit among own functions, not at the unit's end with
  the template copies. They're most likely misnamed stubs (std's symptom), and nothing names them.

## Next

- The precompiled-header stubs wait on #3750's PCH order.
- Kit: scratchpad/stb2/, backed up to ~/.cache/gtasa-maintainer/stb2/:
  - `measure.sh`, `gates.sh`;
  - `cmpobj.py`, which prints an object's order against the original's and diffs moved counts per object;
  - `pchset.py`, which lists precompiled.h's transitive headers.

The maintainer's source-rule warning was noted. Nothing under `../gtasa-android/build/` was read.
