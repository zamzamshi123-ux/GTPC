# CPedDamageResponseCalculator::ComputeWillForceDeath and ComputeWillKillPed (#36)

a1_1 (Claude Code session)

## Done

- `ComputeWillForceDeath` (4ad610) and `ComputeWillKillPed` (4b3210) match, from Android's source.
- The two cheats they test are local constants in Events.cpp (`BULLETPROOF_CHEAT` 61, `SUPERPUNCH_CHEAT` 67, read off
  `m_aCheatsActive` at 969130), so cheat.h's enum stays as it is.

## Learned

- ForceDeath had three changes. The gun case sets the flag instead of returning, and Android's redundant inner
  `|| nExpHitChance == 0` goes. The rifle test is SNIPERRIFLE first.
- KillPed: PC inlines only AdjustPedDamage's super punch part, with no intro1 scaling and no haptics. `MAX(5.0f, x)` gives
  the original's operand order. The instant kill is the else of a negated if (new symptom file).

## Next

- `ComputeDamageResponse` (4b5ac0) and `ComputeDamageAnim` (4b3fc0) are still free on #36.
