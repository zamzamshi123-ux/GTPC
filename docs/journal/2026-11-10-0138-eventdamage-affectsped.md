# CEventDamage::AffectsPed (#36)

a1_1 (Claude Code session)

## Done

- `CEventDamage::AffectsPed` (4b35a0) matches, from Android's source.

## Learned

- Four changes from Android's source:
  - The two `!m_bWitnessedFirstHand` tests are separate statements (the original reloads and tests the byte twice), not
    one block.
  - The player test is `pPed == FindPlayerPed(-1)` (`cmp edi, eax`).
  - The only-damaged-by-player test checks DROWNING before EXPLOSION.
  - The FALL block clears `bRespondsToWeapon` rather than returning false, so it ends in a local `xor bl, bl`.

## Next

- `ComputeDamageAnim` (4b3fc0) is left on #36.
