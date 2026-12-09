# 2026-11-09: Game/Peds/PedIntelligence.cpp copies other files emit (#55)

**Done:** 8 functions of #55 are inline copies that other compiled files already emit, and each matches its file's own
copy byte for byte, so they're recorded there with no new source: `CPedIntelligence::GetCurrentEventType` (4abe60, from
TaskJumpFall.cpp), `CPedIntelligence::GetCurrentEvent` (4abe70), `CEventScriptedAttractor`'s constructor and destructor
(5fef40, 5fef70), all three from PedIntelligence.cpp, and the constructors and destructors of
`CEventAcquaintancePedRespect` and `CEventAcquaintancePedDislike` (5ff010, 5ff030, 5ff190, 5ff1b0, from TaskGoTo.cpp).

**Learned:** their labels (`Class__Method`) aren't read by `c++filt`, which is why earlier scans missed them
(docs/symptoms, `labels-c-plus-plus-filt-cant-read`, in #1326).

**Left:** the rest of #55, as before.
