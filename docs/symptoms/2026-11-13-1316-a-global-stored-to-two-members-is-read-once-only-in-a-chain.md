# A global stored to two members is read once only in a chained assignment

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: order

**Symptom:** the original loads a global once and stores it to two members through a register copy (`mov edx,
[CTimer::m_snTimeInMilliseconds]; mov eax, edx; mov [esi + 0a04h], edx; mov [esi + 504h], eax`), where two statements
(`m_A = CTimer::GetTimeInMilliseconds(); m_B = CTimer::GetTimeInMilliseconds();`, as Android writes them) load the global
again after the first store, since cl can't tell the member store doesn't change it.

**Seen:** `CHeli::ProcessControl` (6c7050) has it three times; `m_LastTimeGunFired = m_LastTimeSearchLightWasTooFarAwayToShoot
= CTimer::GetTimeInMilliseconds();` at each gave the original's load and copy (one site 30 -> 28 normalised instructions,
the three with the rest of the function's fixes to a match). Where the same function keeps the time across a call (the talk
timer), Android's `UInt32 timer = CTimer::GetTimeInMilliseconds();` local is what the original has instead.

**Try:** for a global read once and stored to two places with a `mov reg, reg` copy, a chained assignment; for a store of
the same register twice, see 2026-11-11-1900 (store the second from the first).
