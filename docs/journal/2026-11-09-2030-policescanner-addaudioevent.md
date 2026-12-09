# CAEPoliceScannerAudioEntity::AddAudioEvent

**Done:** #127's `AddAudioEvent` (`4e71e0`), from Android's `Code/Audio/AEPoliceScannerAudioEntity.cpp`, matches, with
Android's eight lookup tables defined in `src/Game/Audio/AEPoliceScannerAudioEntity.cpp`.

**Learned:**

- This build has the tables in `.data`, not `.rdata`, so they're defined without Android's `const`. Their values are
  Android's.
- Where it isn't Android's: the crime type test is `CrimeType <= CRIME_POSSESSION_GUN || CrimeType >= MAX_CRIMES`
  (`cmp esi, 1; jle` and `cmp esi, 17h; jge`), the random instruction is `GetRandomNumberInRange(0, 3)`, the player ped
  starts `NULL` at its declaration (it's stored before the event test), `bNorthOrSouthUsed` starts `false` at its
  declaration (`xor bl, bl` at the top) and has no `else`, and the vehicle and colour lookups are tested `>= 0` with no
  colour 6 test.
- The tables have to be defined in the binary's order (symptoms/2026-11-09-2030).

**Next:** `Service` (`4e7630`), still a draft, and the QuickTime functions of this chunk, which aren't the scanner's.
