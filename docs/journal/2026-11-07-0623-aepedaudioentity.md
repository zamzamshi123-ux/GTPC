# 2026-11-07: CAEPedAudioEntity, twelve of eighteen (#124)

**Done:** `Initialise`, `UpdateJetPack` (`sub_4e0ee0`), `StopJetPackSound`, `Terminate`, `HandleSkateEvent`,
`HandleLandingEvent`, `HandlePedSwing`, `HandleSwimSplash`, `HandleSwimWake`, `TurnOnJetPack`, `TurnOffJetPack` and
`PlayShirtFlap` (`sub_4e2a90`) match. `UpdateParameters` is a draft with 2 bytes left. `HandleFootstepEvent`
(`sub_4e13a0`), `HandlePedHit` (`sub_4e1cc0`), `HandlePedJacked` (`sub_4e2350`), `AddAudioEvent` and `Service`
(`sub_4e2ee0`) stay in asm, untried beyond a first compile (500 to 1150 bytes off). The run of 16-byte getters and setters
after `nullsub_119`, `0Iostream_init`, the destructor at `5de920` and `sub_5DE980` stay in asm too.

**Learned:** the class's PC layout is Android's (0x15c bytes), so the header is Android's now. The jetpack tuning
values differ from Android's: the decrements are positive and subtracted, and the thrust's frequencies are the other way
round. PC also computes six ranges (MAX - MIN) at startup, in static initializers still in asm (`sub_84c780` to
`sub_84c820`), so `AE_JETPACK_THRUST_FREQ_RANGE` is declared without its initialiser, as cl would otherwise add one in
`.CRT$XCU`. The other five ranges, and a second 0.56 at `8ae5fc`, have no Android names and aren't used by anything
compiled here, so they aren't declared. `Audio/PC/SoundBankSlots.h`, `SoundBanks.h` and `Sounds.h` are Android's, copied
as `GameAudioEvents.h` was. Two new files in `docs/symptoms/`.

**Decided:** `CAEVehicleAudioEntity` gets `VehicleAudioType` (0x80) the way it already has `BassSetting` and the radio
fields, rather than the whole `tVehicleAudioSettings`, so that nothing else using those fields changes.

**Decided (2026-11-08, on rebasing to main):** `AESoundManager.h` stays as it is on main. Moving `CAESound`'s flag
enum into it swapped registers in `CAEPoliceScannerAudioEntity::PlayLoadedDialogue`, so `AEPedAudioEntity.cpp` declares the
two flags it uses itself. Main's `tVehicleAudioSettings` replaced this branch's `VehicleAudioType` field, and main's
`GetUsingParachute` declaration is the one kept.

**Next:** the five functions left. `HandlePedHit` already needs its defaults at their declarations and a null test of the
weapon, as `HandlePedSwing` did.
