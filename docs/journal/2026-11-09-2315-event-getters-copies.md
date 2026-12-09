# Five event getters, copies PedIntelligence.cpp and TaskGoTo.cpp emit (#55)

**Done:** inline copies that compare byte for byte with what other compiled files already emit, accepted from there with
no new source: `CEventScriptedAttractor::GetEventType` (5fef80, from PedIntelligence.cpp), and
`CEventAcquaintancePedRespect`'s and `CEventAcquaintancePedDislike`'s `GetEventType` (5ff040, 5ff1c0) and
`GetEventPriority` (5ff8b0, 5ff8d0), from TaskGoTo.cpp.

**Left:** the rest of #55, as before.
