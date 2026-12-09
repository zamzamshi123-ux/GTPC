# Inline copies whose bytes several names share, part 4

## Done

- 27 copies that the file after their run emits under two or more names match, tied by where their references go:
  6 where only one name's references are to the right symbols at all (the four `CPools` getters at `404550`-`404580`,
  `IsLoadingPriority` and `IsCutsceneProcessing`), and 21 where every name "matches" but only one lands its global on
  the aliased label with no offset.

## Learned

- `try-func.py` says `matches` for a getter of any field of a global, as it reads the global's address back from the
  asm ([symptom](../symptoms/2026-11-11-0907-try-func-matches-a-getter-of-any-field-of-the-same-global.md)).
- The order of a file's copies in our objects is no reliable tie-breaker (279 of 3045 neighbouring pairs reversed).

## Next

- The other 100 of the 127 stay in asm: identical getters with no reference, or with references only to unaliased labels.
