# Untried copies, round 6 a (folders before J, out of order)

**Done:** #1943's windowless comparison (every untried slot against every unaccepted function of every `build/src` and
`build/src-nonmatching` object, keeping names whose earliest defining object is a neighbour of the slot) over the folders
before "J", in units no open PR touches. 36 copies matching: 15 single candidates (script13, script5, script9,
AnimBlendUpdate, AEFireAudioEntity, AERadioTrackManager, AEScriptAudioEntity, Events, EventHandler), the two
FileLoader_overlay flag setters by Android's order of use (`SetWetRoadReflection` just before `SetIsCodeGlass`), two
IplStore copies and Events' `log10f`/`CMaths::Log10` pair by object order, the shared-byte getters of Events.cpp and
EventHandler.cpp by elimination (symptom 0826), and hud's `CTaskSimpleUseGun::GetSkipAim` (`588840`) by compiling the
draft `CHud::DrawCrossHairs` outside NONMATCHING (still a draft; every matched function in hud.cpp stays matched).

**Learned:** the pairs of identical slots left after the windowless pass mostly fall to neighbours in the object plus a
count of candidates against slots. `4bc460` (accepted in #919 as `CEventHandlerHistory::GetStoredActiveEvent`) sits
between `CTaskComplexSeekEntity<CEntitySeekPosCalculator>`'s copies, and the object places `GetStoredActiveEvent` between
`CEventHandlerHistory::GetCurrentEvent` and `CEventHandler::GetCurrentEventType`, the original's `4b8cb0`: the two names
are probably swapped (same bytes), so `4b8cb0` was left rather than given `GetSeekEntity`.

**Next:** `4abcc0`/`4abd00`/`4b85f0` (`mov eax, [ecx+14h]`: GetInflictor, GetTaskDefault, GetAcquaintancePed, no order
evidence); `4b8cb0` with the `4bc460` swap; Pools.cpp's `CPool` `GetIsFree`/`SetIsFree`/`SetReference` run (`54f6a0`-`54f9f0`:
nine SetIsFree/SetReference pairs match the nine unaccepted pool types, but the original has GetIsFree before 7 of them
where ours emits it for 2); player.cpp's `56da30`/`56da40` (two identical slots, one candidate).
