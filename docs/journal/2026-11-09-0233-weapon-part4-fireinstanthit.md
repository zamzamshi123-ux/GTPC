# Weapon.cpp part 4: FireInstantHit

**Done:** `CWeapon::FireInstantHit` (`73fb10`, 0x1850 bytes) matches, with its EH funclet. It needed Android's six
weapon globals (`fPlayerAimScale`, `fPlayerAimScaleDist`, `fPlayerAimRotRate`, `SHOTGUN_SPREAD_RATE`,
`SHOTGUN_NUM_PELLETS`, `SPAS_NUM_PELLETS`), defined with their values in Weapon.cpp, and `TaskAttack.h` for
`CTaskSimpleUseGun::GetSkipAim`. The first try from Android's source was already within a handful of differences; the PC
differences are in the two symptom files of the same time.

**Learned:** an empty `if` reproduces a dropped call (`IsPlayer` after the interesting event). The rest is in the symptom
files.

**Drafts:** short tries on the six drafts (FireInstantHitFromCar's sum order, FireSniper's dead `bl`, DoDoomAiming's
product order) changed nothing: an empty `if (bFiredByPlayer) {}` in three places, the bounding box first or with other
accessors, `!bIgnore` dropped, the subtractions reversed. They stay drafts with their comments.

**Next:** the drafts as their comments say; DoBulletImpact's dead argument slots last.
