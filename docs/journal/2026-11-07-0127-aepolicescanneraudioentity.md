# 2026-11-07: AEPoliceScannerAudioEntity.cpp

**Done:** 12 of `CAEPoliceScannerAudioEntity`'s functions from #127, and two drafts: `PlayLoadedDialogue`, with 2 bytes left, and
`Service`, with 23. `AddAudioEvent` is still in asm, as it needs the zones, `CPlayerPed`, the vehicle's audio entity and its tables.

**Learned:** PC keeps the scanner's delays and volume offsets in a table of globals from 0x8C8140, which code reads with `word ptr` for
the one at 0x8C814C. Android has them all as constants, so they have placeholders here. `Service`'s jump table has entries for the
states that do nothing, which only appears if those cases `return` rather than `break`: with `break` cl drops them and writes a chain
of `sub`s.

**Decided:** the rest of the issue's functions, labelled for QuickTime, aren't this class's and were left. #134 was claimed and released
without starting, as Android's streaming channel is written for OpenAL and PC's for DirectSound.

**Next:** `AddAudioEvent`, and the two drafts.
