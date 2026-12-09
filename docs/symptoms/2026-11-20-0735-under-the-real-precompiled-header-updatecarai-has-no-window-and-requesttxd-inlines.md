# Under the real precompiled header, UpdateCarAI has no window and RequestTxd gets inlined

Family: tools

**Symptom:** with the 20 headers the original's `.bss` points to precompiled (below), a full build links but differs
in nine functions. Seven of them are count windows, but two don't move with any shift:
- `CCarAI::UpdateCarAI` (41da30): two GetPosition() pointers swap slots (`[esp+14]`/`[esp+1c]` at 41ebc3/41ebcc).
- `CStreaming::RequestModel` (4087e0): cl inlines `RequestTxd`, where the original calls its copy (407100).

Measured with realpch's scratch tools, on 6ee9c8519 plus #3556:

- **The header list.** This was the list (`GTASA_PCH_FILE`), in this order, each in a `#ifdef __cplusplus`:
  Timer.h, Clock.h, FileMgr.h, Draw.h, TxdStore.h, Streaming.h, AnimManager.h, CutsceneMgr.h, Renderer.h, specialfx.h,
  pointlights.h, weather.h, PC_PlantsMgr.h, CustomCarEnvMapPipeline.h, shopping.h, tag.h, entryexits.h, ColStore.h,
  stuntjump.h and loadingscreen.h.
  - It is pchbss's 19 headers plus ColStore.h. ColStore.h's case is the same as theirs: #3382 moved
    `CColStore::IsValidSlot`, `GetFirstModel` and `GetLastModel` out of it because the original has `ms_pColPool`
    before `m_onlyBB`.
  - With ColStore.h precompiled and Android's three bodies back in the class, ColStore.cpp's `.bss` is still the
    original's, and ColStore.cpp and FileLoader.cpp match.
  - The list leaves out GenericGameStorage.h, whose windows.h breaks most units (#3556), and Camera.h, handlingMgr.h
    and anything that includes Camera.h (pchbss).
  - Under it, `bss-order.py` gives Clock.cpp and FileMgr.cpp the original's whole order, and streaming.cpp 42 of 55
    in order where the empty header gives 39.
- **4087e0 is inlining, not a count.** No shift of -32..+31 gives its bytes. The cause is `RequestTxd`, an inline free
  function (#3258's placeholder) whose only callers are in streaming.cpp:
  - Under the empty header cl calls RequestTxd's copy from RequestModel, as the original does.
  - Once Streaming.h is precompiled, cl inlines it there.
  - Defined in streaming.cpp instead, ahead of the statics, it isn't inlined. Every function of streaming.cpp then
    matches under both the empty header and the real one.
- **41da30 can't be moved by additions anywhere.** It differs with Streaming.h alone precompiled too. Nothing gives its
  bytes:
  - `extern int` pads ahead of the unit at every count from 0 to 320, and at 770 to 830 in steps of 6;
  - pads at the top of the precompiled header (0..63);
  - pads at its end (1..320);
  - pads right after Streaming.h (1..256);
  - a class of 1..130 static member declarations at its end;
  - 0..200 static member declarations added inside CStreaming.

  Only removing CStreaming's body-less member declarations from the precompiled copy gives it back:
  - Removing lines 148-268 (about 120 declarations) does.
  - Removing 88-268, 148-328 or more does too.
  - Removing 88-208, 208-328, 148-208, 208-268, 178-238 or less doesn't.

  Our Streaming.h already has every one of Android's CStreaming members. So nothing backed can be removed, and
  nothing can be added that helps. Removing #2674's KeepIt probes, in any of the 31 subsets, doesn't help either, and neither does adding one more
  around any one of the 51 other `pVehicle->AutoPilot.pTargetEntity` loads in the function.
  UpdateCarAI's two GetPosition() pointers are ranked by their C2 temporaries' numbers mod 4 (#2674's notes), and
  under the real header those numbers follow what's precompiled, not the unit's count.
- **The other seven are windows.** These are the shifts ahead of the unit that keep every function of each unit, out
  of -32..+31 (`count-windows.py` with 41da30, 4087e0 and 710d50 added to its list):

  | unit | shifts |
  |---|---|
  | PedGroup.cpp | +6..+11 |
  | Camera.cpp | -20..-18 |
  | AEPoliceScannerAudioEntity.cpp | -32..-30, -2, -1, +29..+31 |
  | Stats.cpp | +3, +4, +11..+14, ... |
  | StencilShadows.cpp (`RenderStencilShadowVolumes`, 710d50, a new one) | -27..-9, +12..+16 |
  | ControllerConfig.cpp | -6..+2, ... |
  | the others | 0 inside a wide window |

  So a payment of +11 made inside the precompiled header (about 11 symbols of libGTASA-only declarations in its
  headers, as the pool below has) lands PedGroup, Stats and all the wide ones at once. Camera.cpp,
  AEPoliceScannerAudioEntity.cpp and StencilShadows.cpp would then need payments of their own.
- **The pool for a payment inside the precompiled header.** These are declarations libGTASA's DWARF has, no libGTASA
  unit defines, and our copies of the headers lack:
  - CClock::SetMillisecondsPerGameMinute and GetMillisecondsPerGameMinute;
  - CDraw::InitialiseFog;
  - CTxdStore::GetSize, GetTxdHashKey and GetTxdName;
  - CRenderer::RenderOneFadingObject and GetFadeDistance;
  - CLightFx::DrawQuad (28 parameters);
  - CPointLights::RenderSmogEffect;
  - CPlantMgr's two `_ProcessEntryCollisionData`;
  - CCustomCarEnvMapPipeline's four data-pointer getters;
  - CTagManager::RenderCB and CreateTagPipeline;
  - CLoadingScreen::IsPaused and Paused;
  - CVector's `*=`, CVector2D's `-=`, CRect's `+=`, and CQuaternion's `*=` and `/=`;
  - CAnimBlendAssocGroup::GetGroupId.

**Try:** nothing lands yet. The switch to the real precompiled header is blocked on UpdateCarAI (41da30), which no
backed declaration moves: its form under #2674 has to be found again for the real header first. RequestModel only
needs RequestTxd defined in streaming.cpp, and the seven windowed units can be paid as the table says.
