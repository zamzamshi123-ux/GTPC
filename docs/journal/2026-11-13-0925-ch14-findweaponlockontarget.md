# 2026-11-13: CPlayerPed::FindWeaponLockOnTarget read again, still a draft (ch14)

**Done** (#243, Game/Peds/PlayerPed.cpp): `CPlayerPed::FindWeaponLockOnTarget` (60dc50) is unchanged in code, 129
bytes off; its comment gains what was measured. This was the third draft of the job: the other two matched
(`CTaskSimpleDead::ProcessPed`, #2200, and `CPointLights::RenderFogEffect`, #2201).

**Learned:**
- ch10's next step, a probe store of an integer zero round the pad's type tests
  (docs/symptoms/2026-11-13-0551-*), says the zero register there is not one reference short: the probe is written
  as an immediate, or from eax inside the `== PEDTYPE_PLAYER1` branch, and the tests stay `test eax, eax` /
  `push eax`. Where pPad's NULL is assigned (after the first or second statement, or where it is) and a local for
  the type or for GetPad's index change no byte.
- `frame-model.py original` shows the frame is the original's but for `pool` and the slot offset's temporary in each
  other's slots, and those follow the scratch registers, which are one turn off through the ped loop's cone test
  (docs/symptoms/2026-11-13-0350-*: cl hands eax, ecx and edx out in turn, and the turn carries from block to
  block). So the loop's differences are most likely the trace of one earlier difference, not their own.

**Next:** find what moves the turn by one ahead of the ped loop: the pad's `cmp eax, esi` / `push esi` and the tag
search's zero in esi are the two candidates, and both are a zero the original keeps in esi where ours has none.
