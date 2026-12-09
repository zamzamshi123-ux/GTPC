# 2026-11-09: gangwars.cpp and gamelogic.cpp, the rest (#42, #41)

**Done:** in gangwars.cpp, `CreateAttackWave` (444810), `Update` (446610), `MakeEnemyGainInfluenceInZone` (445fd0) and
`CanPlayerStartAGangWarHere` (443f80) match, and so do `CPed::SetShootingAccuracy`, `SetDesiredHeading` and
`SetCurrentHeading` (4438f0, 443900, 443910, the file's out-of-line inline copies, filed under gamelogic.cpp).
`ClearTheStreets` (4444b0), `ReleasePedsInAttackWave` (445c30) and `CPool<CPed>::GetIndex`'s copy (4442d0) are recorded
as equivalent. In gamelogic.cpp, `Update` (442ad0), `UpdateSkip` (442480), `RestorePlayerStuffDuringResurrection`
(442060) and `SetPlayerWantedLevelForForbiddenTerritories` (441770) match, and `SkipCanBeActivated`, `RestorePedsWeapons`
and `DoWeaponStuffAtStartOf2PlayerGame` are equivalent.

**Learned:** the PC differs from Android in places the asm shows: `UpdateSkip` takes the skip on the d-pad's right and
not while leaving a car; the death penalty also clears weapons; `CGangWars::Update` passes 0 to `CreateDefendingGroup`
and adds GW_WARN to the briefs when the player flees. Six symptom files (crack-swapped `test` operands, a byte clamp
that folds to a reload, setne for a bool flag, a switch for the funclet order, a heading kept on the x87 stack, and
inline copies before a file).

**Decided:** `CreateDefendingGroup` stays a draft compiled outside `NONMATCHING`, as the matching build needs it to emit
the two heading setters. gamelogic.cpp now includes Collision.h and TimeCycle.h instead of declaring its own
`CCollision` and `CTimeCycle`; Pad.h gains `DisableControlsShortCut` and PostEffects.h `m_waterEnable`.

**Left:** `TellGangMembersTo` (only the crack's swapped `test` operands, which `--equivalent` won't take),
`CreateDefendingGroup` (5 bytes of scheduling in the cars' loop), `PickZoneToAttack` (the inner loop's pointer base) and
`CalcDistanceToForbiddenTrainCrossing` (x87 allocation: the original keeps the vector on the stack) as drafts;
`sub_441420` has no name to give it; `sub_446F70`/`sub_446F80` are garages.cpp's `CPad` inline copies.
