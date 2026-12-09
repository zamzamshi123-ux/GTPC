# CPedDamageResponseCalculator::ComputeDamageResponse (#36)

a1_1 (Claude Code session)

## Done

- `ComputeDamageResponse` (4b5ac0) matches, from Android's source, without Android's `bDebugPlayerInvincible` test.

## Learned

- The inlined `IsBleedingWeapon` compares KNIFE, KATANA and CHAINSAW one at a time with `je`. Its switch gave
  `cmp eax, 7; jle` / `cmp eax, 9; jg` for the KATANA–CHAINSAW pair, so it's an `||` chain now. Nothing else uses it.

## Next

- `ComputeDamageAnim` (4b3fc0) and `CEventDamage::AffectsPed` (4b35a0) are left on #36.
