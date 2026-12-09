# 2026-11-11: Control near-miss drafts (part c)

**Done:** re-checked every Control draft on top of #1783: `SteerAICarWithPhysicsFollowPath` (434900) and
`GetRoadBlockNodeInfo` (460ee0) match as written (#1783's bracketed GetCoorsX/Y). Matched `FlyAIHeliInCertainDirection`
(429a70, Android's GetMatrix()) and `CShopping::LoadStats` (49b6a0, GetKey with one return). Closer: PossiblyFireHSMissile
122 to 5, PickZoneToAttack 111 to 81, UpdateCarOnRails 716 to 648, TestCollisionBetween2MovingRects 612 to 440 (plain
stores for `MinVal = MaxVal = 1.0f` in three arms), ProcessCommands1100To1199 1231 to 1226 (DEGTORAD).

**Learned:** the three symptom files of this time. DEGTORAD didn't move 2500To2599 or 1200To1299.

**Next:** the script switches left (1800To1899, 1700To1799, 2500To2599) are all stack-slot colouring; 2000To2099's
2 bytes are the ADD_STUNT_JUMP end-box x87 operand (brackets over the whole function tried); RemoveFromResourceManager
and ReadStreamedScriptData are SecuROM sequences `--equivalent` can't take yet.
